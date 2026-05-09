import request from './request'

export interface LoginForm {
  username: string
  password: string
}

export interface RegisterForm {
  username: string
  password: string
  phone?: string
}

export interface UserInfo {
  id: number
  username: string
  phone?: string
  role: string
  status: string
  create_time: string
}

export interface TokenResponse {
  access_token: string
  token_type: string
  user: UserInfo
}

export const authApi = {
  login: (data: LoginForm) => {
    const formData = new FormData()
    formData.append('username', data.username)
    formData.append('password', data.password)
    return request.post<TokenResponse>('/auth/login', formData)
  },
  
  register: (data: RegisterForm) => {
    return request.post<TokenResponse>('/auth/register', data)
  },
  
  getUserInfo: () => {
    return request.get<UserInfo>('/user/info')
  }
}
