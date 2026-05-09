import request from './request'

export interface PesticideItem {
  id: number
  disease_name: string
  pesticide_name: string
  pesticide_type: string | null
  usage: string | null
  precautions: string | null
  safety_interval: string | null
  create_time: string
}

export const pesticideApi = {
  getList: (disease_name?: string) =>
    request.get<PesticideItem[]>('/pesticides/list', { params: { disease_name } }),
  getById: (id: number) => request.get<PesticideItem>(`/pesticides/${id}`),
  generate: () => request.post<{ message: string; count: number }>('/pesticides/generate'),
}
