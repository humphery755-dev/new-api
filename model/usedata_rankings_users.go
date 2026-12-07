package model

type RankingUserTotal struct {
	UserID           int    `json:"user_id"`
	Username         string `json:"username"`
	PromptTokens     int64  `json:"prompt_tokens"`
	CompletionTokens int64  `json:"completion_tokens"`
	RequestCount     int64  `json:"request_count"`
	TotalTokens      int64  `json:"total_tokens"`
}

const (
	defaultRankingUserLimit = 20
	// rankingUserTotalExpr is the total-token basis shared by the per-user
	// leaderboard and its Share denominator.
	rankingUserTotalExpr = "coalesce(sum(logs.prompt_tokens), 0) + coalesce(sum(logs.completion_tokens), 0)"
)

func GetRankingUserTotals(startTime int64, endTime int64, limit int) ([]RankingUserTotal, error) {
	if limit <= 0 {
		limit = defaultRankingUserLimit
	}
	var rows []RankingUserTotal
	query := LOG_DB.Table("logs").
		Select("logs.user_id as user_id, max(logs.username) as username, "+
			"coalesce(sum(logs.prompt_tokens), 0) as prompt_tokens, "+
			"coalesce(sum(logs.completion_tokens), 0) as completion_tokens, "+
			"count(*) as request_count, "+rankingUserTotalExpr+" as total_tokens").
		Where("logs.type = ?", LogTypeConsume).
		Where("logs.username <> ''").
		Group("logs.user_id").
		Having(rankingUserTotalExpr + " > 0").
		Order("total_tokens DESC, logs.user_id ASC").
		Limit(limit)
	if startTime > 0 {
		query = query.Where("logs.created_at >= ?", startTime)
	}
	if endTime > 0 {
		query = query.Where("logs.created_at <= ?", endTime)
	}
	if err := query.Find(&rows).Error; err != nil {
		return rows, err
	}
	if err := fillRankingUserCurrentUsernames(rows); err != nil {
		return nil, err
	}
	return rows, nil
}

// fillRankingUserCurrentUsernames replaces the log-derived username with the
// current users.username when it is non-empty. Logs may live in a separate
// database, so users are looked up from the main database in memory.
func fillRankingUserCurrentUsernames(rows []RankingUserTotal) error {
	if len(rows) == 0 {
		return nil
	}
	userIDs := make([]int, 0, len(rows))
	for i := range rows {
		userIDs = append(userIDs, rows[i].UserID)
	}
	var users []User
	if err := DB.Select("id", "username").Where("id IN ?", userIDs).Find(&users).Error; err != nil {
		return err
	}
	currentNames := make(map[int]string, len(users))
	for i := range users {
		currentNames[users[i].Id] = users[i].Username
	}
	for i := range rows {
		if username := currentNames[rows[i].UserID]; username != "" {
			rows[i].Username = username
		}
	}
	return nil
}

func GetRankingUserTokenTotal(startTime int64, endTime int64) (int64, error) {
	var total int64
	query := LOG_DB.Table("logs").
		Select(rankingUserTotalExpr).
		Where("logs.type = ?", LogTypeConsume).
		Where("logs.username <> ''")
	if startTime > 0 {
		query = query.Where("logs.created_at >= ?", startTime)
	}
	if endTime > 0 {
		query = query.Where("logs.created_at <= ?", endTime)
	}
	err := query.Scan(&total).Error
	return total, err
}
