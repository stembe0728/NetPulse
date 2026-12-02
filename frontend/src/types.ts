export interface Device {
  device_id: string
  device_name: string
  device_type: string
  ip_address: string
  status: 'online' | 'offline' | string
}
