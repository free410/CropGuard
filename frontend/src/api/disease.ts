import request from './request'

export interface DetectResult {
  crop_name: string
  disease_name: string
  confidence: number
  severity: string
  suggestion: string
}

export interface RecordItem {
  id: number
  user_id: number
  image_url: string
  crop_name: string
  disease_name: string
  confidence: number
  severity: string
  suggestion?: string
  create_time: string
}

export interface RecordListResponse {
  total: number
  items: RecordItem[]
}

export const detectApi = {
  upload: (file: File) => {
    const formData = new FormData()
    formData.append('file', file)
    return request.post<DetectResult>('/detect/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    })
  }
}

export const recordApi = {
  getList: (params: {
    page?: number
    page_size?: number
    disease_name?: string
    start_date?: string
    end_date?: string
  }) => {
    return request.get<RecordListResponse>('/records', { params })
  },
  
  getDetail: (id: number) => {
    return request.get<RecordItem>(`/records/${id}`)
  },
  
  delete: (id: number) => {
    return request.delete(`/records/${id}`)
  }
}
