import request from './request'

export interface FavoriteItem {
  id: number
  user_id: number
  disease_id: number | null
  record_id: number | null
  create_time: string
  title?: string
  subtitle?: string
  image_url?: string
}

export const favoriteApi = {
  getList: () => request.get<{ items: FavoriteItem[] }>('/favorites/list'),
  add: (data: { disease_id?: number; record_id?: number }) =>
    request.post<{ message: string; id?: number }>('/favorites/add', data),
  remove: (id: number) => request.delete<{ message: string }>(`/favorites/${id}`),
}
