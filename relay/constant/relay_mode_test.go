package constant

import (
	"testing"

	"github.com/QuantumNous/new-api/relaykit/types"
	"github.com/stretchr/testify/assert"
)

func TestPath2RelayMode(t *testing.T) {
	tests := []struct {
		path string
		want int
	}{
		{path: "/v1/alpha/search", want: RelayModeAlphaSearch},
		{path: "/v1/alpha/search?foo=1", want: RelayModeAlphaSearch},
		{path: "/v1/tools/search", want: RelayModeToolsSearch},
		{path: "/v1/tools/fetch", want: RelayModeToolsFetch},
	}
	for _, tt := range tests {
		t.Run(tt.path, func(t *testing.T) {
			assert.Equal(t, tt.want, Path2RelayMode(tt.path))
		})
	}
}

func TestPath2RelayFormat(t *testing.T) {
	tests := []struct {
		path string
		want types.RelayFormat
	}{
		{path: "/v1/chat/completions", want: types.RelayFormatOpenAI},
		{path: "/pg/chat/completions", want: types.RelayFormatOpenAI},
		{path: "/v1/completions", want: types.RelayFormatOpenAI},
		{path: "/v1/messages", want: types.RelayFormatClaude},
		{path: "/v1/responses", want: types.RelayFormatOpenAIResponses},
		{path: "/v1/responses/compact", want: types.RelayFormatOpenAIResponsesCompaction},
		{path: "/v1/embeddings", want: types.RelayFormatEmbedding},
		{path: "/v1/rerank", want: types.RelayFormatRerank},
		{path: "/v1/tools/search", want: types.RelayFormatDeepSeekTools},
		{path: "/v1beta/models/gemini-pro:generateContent", want: types.RelayFormatGemini},
		{path: "/v1/models/gemini-pro:generateContent", want: types.RelayFormatGemini},
		{path: "/v1/realtime", want: types.RelayFormatOpenAIRealtime},
		{path: "/v1/audio/speech", want: types.RelayFormatOpenAIAudio},
		{path: "/unknown", want: ""},
	}
	for _, tt := range tests {
		t.Run(tt.path, func(t *testing.T) {
			assert.Equal(t, tt.want, Path2RelayFormat(tt.path))
		})
	}
}
