import request from './request'
import type { UserInfo } from './auth'

export interface UserListResponse {
  total: number
  items: UserInfo[]
}

export interface UserUpdateForm {
  phone?: string
  role?: string
  status?: string
}

export const userApi = {
  getList: (params: {
    page?: number
    page_size?: number
    keyword?: string
  }) => {
    return request.get<UserListResponse>('/user/list', { params })
  },
  
  updateStatus: (id: number, data: UserUpdateForm) => {
    return request.put<UserInfo>(`/user/${id}/status`, data)
  },
  
  delete: (id: number) => {
    return request.delete(`/user/${id}`)
  },
  
  updateInfo: (data: Partial<UserInfo>) => {
    return request.put<UserInfo>('/user/info', data)
  },
  
  changePassword: (oldPassword: string, newPassword: string) => {
    return request.put('/user/password', {
      old_password: oldPassword,
      new_password: newPassword
    })
  }
}
