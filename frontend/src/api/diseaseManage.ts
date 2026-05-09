import request from './request'

export interface DiseaseItem {
  id: number
  crop_name: string
  disease_name: string
  disease_type?: string
  symptom?: string
  cause?: string
  prevention?: string
  image_url?: string
  create_time: string
}

export interface DiseaseListResponse {
  total: number
  items: DiseaseItem[]
}

export const diseaseApi = {
  getList: (params: {
    page?: number
    page_size?: number
    crop_name?: string
    keyword?: string
  }) => {
    return request.get<DiseaseListResponse>('/diseases', { params })
  },
  
  getDetail: (id: number) => {
    return request.get<DiseaseItem>(`/diseases/${id}`)
  },
  
  create: (data: Partial<DiseaseItem>) => {
    return request.post<DiseaseItem>('/diseases', data)
  },
  
  update: (id: number, data: Partial<DiseaseItem>) => {
    return request.put<DiseaseItem>(`/diseases/${id}`, data)
  },
  
  delete: (id: number) => {
    return request.delete(`/diseases/${id}`)
  },
  
  getAllCrops: () => {
    return request.get<{ items: string[] }>('/diseases/all/crops')
  }
}
