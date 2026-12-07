package model

import (
	"os"
	"testing"

	"github.com/glebarez/sqlite"
	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"
	"gorm.io/driver/mysql"
	"gorm.io/driver/postgres"
	"gorm.io/gorm"
	"gorm.io/gorm/clause"
	"gorm.io/gorm/schema"
)

const (
	rankingUserTestStartTime = int64(1000)
	rankingUserTestEndTime   = int64(2000)
)

func seedRankingUserTotalsFixture(t *testing.T) {
	t.Helper()

	users := []User{
		{Id: 1, Username: "alice", Password: "password", AffCode: "alice-aff"},
		{Id: 2, Username: "bob", Password: "password", AffCode: "bob-aff"},
		{Id: 3, Username: "carol", Password: "password", AffCode: "carol-aff"},
		{Id: 4, Username: "dave", Password: "password", AffCode: "dave-aff"},
	}
	for i := range users {
		require.NoError(t, DB.Create(&users[i]).Error)
	}

	logs := []Log{
		{UserId: 1, Username: "alice", CreatedAt: 1100, Type: LogTypeConsume, PromptTokens: 100, CompletionTokens: 50},
		{UserId: 1, Username: "alice", CreatedAt: 1200, Type: LogTypeConsume, PromptTokens: 200, CompletionTokens: 100},
		{UserId: 1, Username: "alice", CreatedAt: 1300, Type: LogTypeTopup, Quota: 500},
		{UserId: 3, Username: "carol", CreatedAt: 1400, Type: LogTypeConsume},
		{UserId: 4, Username: "dave", CreatedAt: 500, Type: LogTypeConsume, PromptTokens: 10, CompletionTokens: 10},
		{UserId: 5, Username: "", CreatedAt: 1500, Type: LogTypeConsume, PromptTokens: 50, CompletionTokens: 50},
		// No users row: the log username is the display-name fallback.
		{UserId: 6, Username: "ghost", CreatedAt: 1500, Type: LogTypeConsume, PromptTokens: 5, CompletionTokens: 5},
		// After the window: must not be ranked or counted in the total.
		{UserId: 7, Username: "frank", CreatedAt: 2500, Type: LogTypeConsume, PromptTokens: 1000, CompletionTokens: 1000},
	}
	for i := range logs {
		require.NoError(t, LOG_DB.Create(&logs[i]).Error)
	}
	// GORM fills prompt_tokens with 0 for a struct zero value; the NULL case
	// must be inserted through raw SQL. The log carries a stale username so the
	// test proves the current users.username wins when it is non-empty.
	require.NoError(t, LOG_DB.Exec(
		"INSERT INTO ? (user_id, username, created_at, type, prompt_tokens, completion_tokens) VALUES (?, ?, ?, ?, NULL, ?)",
		clause.Table{Name: LOG_DB.NamingStrategy.TableName("Log")}, 2, "bob-legacy", int64(1500), LogTypeConsume, 30,
	).Error)
}

func assertRankingUserTotals(t *testing.T) {
	t.Helper()

	rows, err := GetRankingUserTotals(rankingUserTestStartTime, rankingUserTestEndTime, 20)
	require.NoError(t, err)
	require.Len(t, rows, 3)
	assert.Equal(t, RankingUserTotal{
		UserID:           1,
		Username:         "alice",
		PromptTokens:     300,
		CompletionTokens: 150,
		RequestCount:     2,
		TotalTokens:      450,
	}, rows[0])
	assert.Equal(t, RankingUserTotal{
		UserID:           2,
		Username:         "bob",
		PromptTokens:     0,
		CompletionTokens: 30,
		RequestCount:     1,
		TotalTokens:      30,
	}, rows[1])
	assert.Equal(t, RankingUserTotal{
		UserID:           6,
		Username:         "ghost",
		PromptTokens:     5,
		CompletionTokens: 5,
		RequestCount:     1,
		TotalTokens:      10,
	}, rows[2])
	for _, row := range rows {
		assert.NotEqual(t, 7, row.UserID, "log after endTime must not be ranked")
	}

	total, err := GetRankingUserTokenTotal(rankingUserTestStartTime, rankingUserTestEndTime)
	require.NoError(t, err)
	// The row at created_at 2500 would add 2000 and the empty-username row 100
	// if the user filter or time bounds were ignored.
	assert.Equal(t, int64(490), total)

	limited, err := GetRankingUserTotals(rankingUserTestStartTime, rankingUserTestEndTime, 1)
	require.NoError(t, err)
	require.Len(t, limited, 1)
	assert.Equal(t, 1, limited[0].UserID)
	assert.Equal(t, "alice", limited[0].Username)

	emptyRows, err := GetRankingUserTotals(3000, 4000, 20)
	require.NoError(t, err)
	assert.Empty(t, emptyRows)

	emptyTotal, err := GetRankingUserTokenTotal(3000, 4000)
	require.NoError(t, err)
	assert.Zero(t, emptyTotal)
}

// TestGetRankingUserTotalsFromConsumeLogs keeps users and logs in separate
// sqlite databases, so a regression back to querying DB for logs fails loudly.
func TestGetRankingUserTotalsFromConsumeLogs(t *testing.T) {
	originalDB, originalLogDB := DB, LOG_DB
	usersDB, err := gorm.Open(sqlite.Open(":memory:"), &gorm.Config{})
	require.NoError(t, err)
	logsDB, err := gorm.Open(sqlite.Open(":memory:"), &gorm.Config{})
	require.NoError(t, err)
	DB, LOG_DB = usersDB, logsDB

	usersSQLDB, err := usersDB.DB()
	require.NoError(t, err)
	usersSQLDB.SetMaxOpenConns(1)
	logsSQLDB, err := logsDB.DB()
	require.NoError(t, err)
	logsSQLDB.SetMaxOpenConns(1)
	t.Cleanup(func() {
		DB, LOG_DB = originalDB, originalLogDB
		require.NoError(t, usersSQLDB.Close())
		require.NoError(t, logsSQLDB.Close())
	})

	require.NoError(t, DB.AutoMigrate(&User{}))
	require.NoError(t, LOG_DB.AutoMigrate(&Log{}))

	seedRankingUserTotalsFixture(t)
	assertRankingUserTotals(t)
}

func TestGetRankingUserTotalsDatabaseMatrix(t *testing.T) {
	for _, dialect := range []string{"sqlite", "mysql", "postgres"} {
		t.Run(dialect, func(t *testing.T) {
			var driver gorm.Dialector
			switch dialect {
			case "sqlite":
				driver = sqlite.Open(":memory:")
			case "mysql":
				dsn := os.Getenv("TEST_MYSQL_DSN")
				if dsn == "" {
					t.Skip("TEST_MYSQL_DSN not configured")
				}
				driver = mysql.Open(dsn)
			case "postgres":
				dsn := os.Getenv("TEST_POSTGRES_DSN")
				if dsn == "" {
					t.Skip("TEST_POSTGRES_DSN not configured")
				}
				driver = postgres.Open(dsn)
			}
			db, err := gorm.Open(driver, &gorm.Config{NamingStrategy: schema.NamingStrategy{TablePrefix: "rankings_users_test_"}})
			require.NoError(t, err)
			sqlDB, err := db.DB()
			require.NoError(t, err)
			sqlDB.SetMaxOpenConns(1)
			originalDB, originalLogDB := DB, LOG_DB
			DB, LOG_DB = db, db
			t.Cleanup(func() {
				DB, LOG_DB = originalDB, originalLogDB
				require.NoError(t, db.Migrator().DropTable(&Log{}, &User{}))
				require.NoError(t, sqlDB.Close())
			})

			require.NoError(t, db.Migrator().DropTable(&Log{}, &User{}))
			require.NoError(t, db.AutoMigrate(&Log{}, &User{}))

			seedRankingUserTotalsFixture(t)
			assertRankingUserTotals(t)
		})
	}
}
