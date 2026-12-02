import type { Device } from './types'

export async function fetchDevices(signal?: AbortSignal): Promise<Device[]> {
  const response = await fetch('/devices', {
    headers: { Accept: 'application/json' },
    signal,
  })

  if (!response.ok) {
    throw new Error(`Device request failed (${response.status})`)
  }

  const data: unknown = await response.json()
  if (!Array.isArray(data)) {
    throw new Error('Device API returned an unexpected response')
  }

  return data as Device[]
}
