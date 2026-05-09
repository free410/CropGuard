import request from './request'

export interface LogItem {
  id: number
  user_id: number
  action: string
  target_type: string | null
  target_id: number | null
  description: string | null
  ip_address: string | null
  create_time: string
}

export const logApi = {
  getList: (params?: { page?: number; page_size?: number; action?: string }) =>
    request.get<{ total: number; items: LogItem[] }>('/logs/list', { params }),
}
