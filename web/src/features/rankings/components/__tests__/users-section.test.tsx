/*
Copyright (C) 2023-2026 QuantumNous

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU Affero General Public License as
published by the Free Software Foundation, either version 3 of the
License, or (at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
GNU Affero General Public License for more details.

You should have received a copy of the GNU Affero General Public License
along with this program. If not, see <https://www.gnu.org/licenses/>.

For commercial licensing, please contact support@quantumnous.com
*/
import { act, render, screen } from '@testing-library/react'
import i18next from 'i18next'
import { expect, test } from 'vitest'

import { formatNumber } from '@/lib/format'

import { formatTokens } from '../../lib/format'
import { UsersSection } from '../users-section'

const userRow = {
  rank: 1,
  user_id: 1,
  username: 'alice',
  total_tokens: 1500000,
  prompt_tokens: 900000,
  completion_tokens: 600000,
  request_count: 1234,
  share: 0.5,
}

test('a user row shows total tokens with the input, output, and call count breakdown', () => {
  render(<UsersSection rows={[userRow]} />)

  expect(screen.getByText(formatTokens(1500000))).toBeVisible()
  expect(
    screen.getByText(
      `Input ${formatTokens(900000)} · Output ${formatTokens(600000)} · Calls ${formatNumber(1234, 'en')}`
    )
  ).toBeVisible()
})

test('the call count re-formats for the zhCN interface language without an invalid-locale error', async () => {
  render(<UsersSection rows={[userRow]} />)

  // i18next resolves to the active language only when a resource bundle exists.
  if (!i18next.hasResourceBundle('zhCN', 'translation')) {
    i18next.addResourceBundle('zhCN', 'translation', {})
  }
  try {
    await act(() => i18next.changeLanguage('zhCN'))
    expect(
      screen.getByText(
        `Input ${formatTokens(900000)} · Output ${formatTokens(600000)} · Calls ${formatNumber(1234, 'zh-CN')}`
      )
    ).toBeVisible()
  } finally {
    await act(() => i18next.changeLanguage('en'))
  }
})

test('the user leaderboard shows the empty state when no users have activity', () => {
  render(<UsersSection rows={[]} />)

  expect(screen.getByText('No user activity in this period')).toBeVisible()
})
