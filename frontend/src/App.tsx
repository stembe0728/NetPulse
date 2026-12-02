import { useEffect, useState } from 'react'
import { fetchDevices } from './api'
import type { Device } from './types'

type RequestState = 'loading' | 'success' | 'error'

function App() {
  const [devices, setDevices] = useState<Device[]>([])
  const [requestState, setRequestState] = useState<RequestState>('loading')
  const [errorMessage, setErrorMessage] = useState('')

  useEffect(() => {
    const controller = new AbortController()

    fetchDevices(controller.signal)
      .then((records) => {
        setDevices(records)
        setRequestState('success')
      })
      .catch((error: unknown) => {
        if (controller.signal.aborted) return
        setErrorMessage(error instanceof Error ? error.message : 'Unable to load devices')
        setRequestState('error')
      })

    return () => controller.abort()
  }, [])

  const onlineCount = devices.filter((device) => device.status.toLowerCase() === 'online').length
  const offlineCount = devices.filter((device) => device.status.toLowerCase() === 'offline').length

  return (
    <div className="app-shell">
      <header className="topbar">
        <a className="brand" href="/" aria-label="NetPulse dashboard">
          <span className="brand-mark" aria-hidden="true"><i /><i /><i /></span>
          <span>NetPulse</span>
        </a>
        <div className="environment"><span aria-hidden="true" /> Network Operations</div>
      </header>

      <main>
        <section className="page-heading" aria-labelledby="dashboard-title">
          <div>
            <p className="eyebrow">Infrastructure overview</p>
            <h1 id="dashboard-title">Device inventory</h1>
            <p className="subtitle">Live network asset status from the NetPulse API</p>
          </div>
          <span className="live-label"><span aria-hidden="true" /> Live data</span>
        </section>

        {requestState === 'loading' && (
          <section className="state-panel loading-state" role="status" aria-live="polite">
            <span className="loader" aria-hidden="true" />
            <h2>Loading device inventory</h2>
            <p>Connecting to the network service...</p>
          </section>
        )}

        {requestState === 'error' && (
          <section className="state-panel error-state" role="alert">
            <span className="state-icon" aria-hidden="true">!</span>
            <h2>Inventory unavailable</h2>
            <p>{errorMessage}. Confirm that the FastAPI service is running.</p>
          </section>
        )}

        {requestState === 'success' && devices.length === 0 && (
          <section className="state-panel empty-state">
            <span className="state-icon" aria-hidden="true">0</span>
            <h2>No devices found</h2>
            <p>The database returned no inventory records.</p>
          </section>
        )}

        {requestState === 'success' && devices.length > 0 && (
          <>
            <section className="summary-grid" aria-label="Device status summary">
              <article className="summary-card summary-total">
                <div className="summary-heading"><span>Total devices</span><span className="metric-glyph" aria-hidden="true">#</span></div>
                <strong>{devices.length}</strong>
                <p>Managed network assets</p>
              </article>
              <article className="summary-card summary-online">
                <div className="summary-heading"><span>Online devices</span><span className="metric-glyph" aria-hidden="true">↗</span></div>
                <strong>{onlineCount}</strong>
                <p>Responding normally</p>
              </article>
              <article className="summary-card summary-offline">
                <div className="summary-heading"><span>Offline devices</span><span className="metric-glyph" aria-hidden="true">!</span></div>
                <strong>{offlineCount}</strong>
                <p>Needs attention</p>
              </article>
            </section>

            <section className="inventory" aria-labelledby="inventory-title">
              <div className="inventory-header">
                <div>
                  <p className="eyebrow">Asset register</p>
                  <h2 id="inventory-title">Network devices</h2>
                </div>
                <span className="record-count">{devices.length} records</span>
              </div>
              <div className="table-scroll">
                <table>
                  <thead>
                    <tr>
                      <th>Device ID</th>
                      <th>Device Name</th>
                      <th>Device Type</th>
                      <th>IP Address</th>
                      <th>Status</th>
                    </tr>
                  </thead>
                  <tbody>
                    {devices.map((device) => (
                      <tr key={device.device_id}>
                        <td className="device-id" title={device.device_id}>{device.device_id}</td>
                        <td className="device-name">{device.device_name}</td>
                        <td><span className={`type type-${device.device_type.toLowerCase()}`}>{device.device_type}</span></td>
                        <td className="ip-address">{device.ip_address}</td>
                        <td><span className={`status status-${device.status.toLowerCase()}`}><span aria-hidden="true" />{device.status}</span></td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </section>
          </>
        )}
      </main>
      <footer>NetPulse inventory service <span>SQLite · FastAPI · React</span></footer>
    </div>
  )
}

export default App
