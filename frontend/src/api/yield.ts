import request from './request'

export interface YieldRecord {
  id: number
  user_id: number
  crop_name: string
  field_name: string | null
  area: number | null
  planted_area: number | null
  expected_yield: number | null
  actual_yield: number | null
  yield_unit: string
  record_date: string | null
  create_time: string
}

export interface YieldStats {
  crop_name: string
  record_count: number
  total_area: number
  total_expected_yield: number
  total_actual_yield: number
  yield_ref: { avg: number; unit: string }
}

export const yieldApi = {
  getList: (params?: { page?: number; page_size?: number; crop_name?: string }) =>
    request.get<{ total: number; items: YieldRecord[] }>('/yields/list', { params }),
  create: (data: {
    crop_name: string
    field_name?: string
    area?: number
    planted_area?: number
    expected_yield?: number
    actual_yield?: number
    yield_unit?: string
    record_date?: string
  }) => request.post<{ message: string; id: number }>('/yields/create', data),
  getStats: () => request.get<{ stats: YieldStats[] }>('/yields/stats'),
  delete: (id: number) => request.delete<{ message: string }>(`/yields/${id}`),
  generate: () => request.post<{ message: string; count: number }>('/yields/generate'),
}
