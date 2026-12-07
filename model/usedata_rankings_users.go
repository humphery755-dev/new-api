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
	usernameExpr := "coalesce(nullif(users.username, ''), logs.username)"
	var rows []RankingUserTotal
	query := DB.Table("logs").
		Select("logs.user_id as user_id, "+usernameExpr+" as username, "+
			"coalesce(sum(logs.prompt_tokens), 0) as prompt_tokens, "+
			"coalesce(sum(logs.completion_tokens), 0) as completion_tokens, "+
			"count(*) as request_count, "+rankingUserTotalExpr+" as total_tokens").
		Joins("LEFT JOIN users ON users.id = logs.user_id").
		Where("logs.type = ?", LogTypeConsume).
		Where("logs.username <> ''").
		Group("logs.user_id, " + usernameExpr).
		Having(rankingUserTotalExpr + " > 0").
		Order("total_tokens DESC, logs.user_id ASC").
		Limit(limit)
	if startTime > 0 {
		query = query.Where("logs.created_at >= ?", startTime)
	}
	if endTime > 0 {
		query = query.Where("logs.created_at <= ?", endTime)
	}
	err := query.Find(&rows).Error
	return rows, err
}

func GetRankingUserTokenTotal(startTime int64, endTime int64) (int64, error) {
	var total int64
	query := DB.Table("logs").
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
