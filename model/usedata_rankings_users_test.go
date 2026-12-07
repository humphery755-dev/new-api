package model

import (
	"testing"

	"github.com/glebarez/sqlite"
	"github.com/stretchr/testify/assert"
	"github.com/stretchr/testify/require"
	"gorm.io/gorm"
)

func TestGetRankingUserTotalsFromConsumeLogs(t *testing.T) {
	originalDB := DB
	originalLogDB := LOG_DB
	db, err := gorm.Open(sqlite.Open(":memory:"), &gorm.Config{})
	require.NoError(t, err)
	DB = db
	LOG_DB = db
	t.Cleanup(func() {
		DB = originalDB
		LOG_DB = originalLogDB
	})

	sqlDB, err := db.DB()
	require.NoError(t, err)
	sqlDB.SetMaxOpenConns(1)
	require.NoError(t, db.AutoMigrate(&Log{}, &User{}))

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
	}
	for i := range logs {
		require.NoError(t, DB.Create(&logs[i]).Error)
	}
	// GORM fills prompt_tokens with 0 for a struct zero value; the NULL case
	// must be inserted through raw SQL. The log carries a stale username so the
	// test proves the current users.username wins when it is non-empty.
	require.NoError(t, DB.Exec(
		"INSERT INTO logs (user_id, username, created_at, type, prompt_tokens, completion_tokens) VALUES (?, ?, ?, ?, NULL, ?)",
		2, "bob-legacy", int64(1500), LogTypeConsume, 30,
	).Error)
	require.NoError(t, DB.Create(&Log{UserId: 2, Username: "bob", CreatedAt: 1600, Type: LogTypeError}).Error)

	const (
		startTime = int64(1000)
		endTime   = int64(2000)
	)

	rows, err := GetRankingUserTotals(startTime, endTime, 20)
	require.NoError(t, err)
	require.Len(t, rows, 2)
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

	total, err := GetRankingUserTokenTotal(startTime, endTime)
	require.NoError(t, err)
	assert.Equal(t, int64(480), total)

	limited, err := GetRankingUserTotals(startTime, endTime, 1)
	require.NoError(t, err)
	require.Len(t, limited, 1)
	assert.Equal(t, 1, limited[0].UserID)

	emptyRows, err := GetRankingUserTotals(3000, 4000, 20)
	require.NoError(t, err)
	assert.Empty(t, emptyRows)

	emptyTotal, err := GetRankingUserTokenTotal(3000, 4000)
	require.NoError(t, err)
	assert.Zero(t, emptyTotal)
}
