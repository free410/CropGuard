import request from './request'

export interface AlertItem {
  id: number
  user_id: number
  crop_name: string
  disease_name: string
  risk_level: string
  description: string | null
  is_read: number
  create_time: string
}

export const alertApi = {
  getList: (page: number = 1, page_size: number = 10) => request.get<{ items: AlertItem[]; total: number }>('/alerts/list', { params: { page, page_size } }),
  generate: () => request.post<{ message: string; count: number }>('/alerts/generate'),
  markRead: (id: number) => request.post<{ message: string }>(`/alerts/mark-read/${id}`),
  delete: (id: number) => request.delete<{ message: string }>(`/alerts/${id}`),
}
