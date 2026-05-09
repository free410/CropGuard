import request from './request'

export interface CalendarEvent {
  id: number
  user_id: number
  title: string
  content: string | null
  crop_name: string | null
  event_type: string | null
  event_date: string
  is_done: number
  is_public: number
  create_time: string
}

export const calendarApi = {
  getList: (params?: { month?: number; year?: number }) =>
    request.get<{ items: CalendarEvent[] }>('/calendar/list', { params }),
  create: (data: {
    title: string
    content?: string
    crop_name?: string
    event_type?: string
    event_date: string
    is_public?: number
  }) => request.post<{ message: string; id: number }>('/calendar/create', data),
  toggleDone: (id: number) =>
    request.post<{ message: string; is_done: number }>(`/calendar/toggle-done/${id}`),
  generate: () => request.post<{ message: string; count: number }>('/calendar/generate'),
  delete: (id: number) => request.delete<{ message: string }>(`/calendar/${id}`),
}
