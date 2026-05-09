import request from './request'

export interface FeedbackItem {
  id: number
  record_id: number
  user_id: number
  predicted_result: string
  correct_result: string
  feedback_content?: string
  status: string
  create_time: string
}

export interface FeedbackListResponse {
  total: number
  items: FeedbackItem[]
}

export interface FeedbackForm {
  record_id: number
  predicted_result: string
  correct_result: string
  feedback_content?: string
}

export const feedbackApi = {
  submit: (data: FeedbackForm) => {
    return request.post<FeedbackItem>('/feedbacks', data)
  },
  
  getList: (params: {
    page?: number
    page_size?: number
    status?: string
  }) => {
    return request.get<FeedbackListResponse>('/feedbacks', { params })
  },
  
  updateStatus: (id: number, status: string) => {
    return request.put<FeedbackItem>(`/feedbacks/${id}`, { status })
  },
  
  delete: (id: number) => {
    return request.delete(`/feedbacks/${id}`)
  }
}
