package service

import (
	"github.com/QuantumNous/new-api/model"
)

const rankingUserLeaderboardLimit = 20

type RankedUser struct {
	Rank             int     `json:"rank"`
	UserID           int     `json:"user_id"`
	Username         string  `json:"username"`
	PromptTokens     int64   `json:"prompt_tokens"`
	CompletionTokens int64   `json:"completion_tokens"`
	RequestCount     int64   `json:"request_count"`
	TotalTokens      int64   `json:"total_tokens"`
	Share            float64 `json:"share"`
}

// buildRankedUserLeaderboard assembles the user leaderboard rows. The Share
// denominator is the same-basis total of all users' prompt + completion
// tokens, not the model leaderboard total.
func buildRankedUserLeaderboard(startTime, endTime int64) ([]RankedUser, error) {
	totals, err := model.GetRankingUserTotals(startTime, endTime, rankingUserLeaderboardLimit)
	if err != nil {
		return nil, err
	}
	userTokenTotal, err := model.GetRankingUserTokenTotal(startTime, endTime)
	if err != nil {
		return nil, err
	}
	return buildRankedUsers(totals, userTokenTotal), nil
}

func buildRankedUsers(totals []model.RankingUserTotal, totalTokens int64) []RankedUser {
	rows := make([]RankedUser, 0, len(totals))
	for idx, item := range totals {
		rows = append(rows, RankedUser{
			Rank:             idx + 1,
			UserID:           item.UserID,
			Username:         item.Username,
			PromptTokens:     item.PromptTokens,
			CompletionTokens: item.CompletionTokens,
			RequestCount:     item.RequestCount,
			TotalTokens:      item.TotalTokens,
			Share:            rankingShare(item.TotalTokens, totalTokens),
		})
	}
	return rows
}
