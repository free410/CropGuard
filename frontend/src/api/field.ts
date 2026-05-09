import request from './request'

export interface FieldItem {
  id: number
  user_id: number
  field_name: string
  area: number | null
  location: string | null
  crop_name: string | null
  soil_type: string | null
  description: string | null
  create_time: string
}

export const fieldApi = {
  getList: (params?: { page?: number; page_size?: number }) =>
    request.get<{ items: FieldItem[]; total: number }>('/fields/list', { params }),
  create: (data: {
    field_name: string
    area?: number
    location?: string
    crop_name?: string
    soil_type?: string
    description?: string
  }) => request.post<{ message: string; id: number }>('/fields/create', data),
  update: (id: number, data: {
    field_name: string
    area?: number
    location?: string
    crop_name?: string
    soil_type?: string
    description?: string
  }) => request.put<{ message: string }>(`/fields/${id}`, data),
  delete: (id: number) => request.delete<{ message: string }>(`/fields/${id}`),
  generate: () => request.post<{ message: string; count: number }>('/fields/generate'),
}
