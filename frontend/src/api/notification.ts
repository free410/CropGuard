import request from './request'

export interface NotificationItem {
  id: number
  user_id: number
  title: string
  content: string | null
  notify_type: string
  is_read: number
  create_time: string
}

export const notificationApi = {
  getList: (params?: { page?: number; page_size?: number }) =>
    request.get<{ total: number; unread: number; items: NotificationItem[] }>('/notifications/list', { params }),
  markAllRead: () => request.post<{ message: string }>('/notifications/mark-all-read'),
  delete: (id: number) => request.delete<{ message: string }>(`/notifications/${id}`),
}
