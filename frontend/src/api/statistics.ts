import request from './request'

export interface DashboardStats {
  total_detections: number
  today_detections: number
  week_detections: number
  yesterday_detections: number
  week_growth: number
  disease_count: number
  high_risk_count: number
  crop_stats: Array<{ name: string; value: number }>
  severity_stats: Array<{ name: string; value: number }>
  recent_records: Array<{
    id: number
    crop_name: string
    disease_name: string
    confidence: number
    severity: string
    image_url: string
    create_time: string
  }>
  disease_stats: Array<{ name: string; value: number }>
  trend_data: Array<{ date: string; count: number }>
  monthly_stats: Array<{ month: string; count: number }>
  top_diseases: Array<{ name: string; value: number }>
  gallery_images: Array<{
    id: number
    image_url: string
    disease_name: string
    crop_name: string
  }>
}

export interface AdminOverview {
  total_users: number
  active_users: number
  total_records: number
  total_diseases: number
  pending_feedbacks: number
  disease_by_crop: Array<{ name: string; value: number }>
  severity_stats: Array<{ name: string; value: number }>
}

export interface AnalysisData {
  crop_stats: Array<{ name: string; value: number }>
  severity_stats: Array<{ name: string; value: number }>
  monthly_stats: Array<{ month: string; count: number }>
  top_diseases: Array<{ name: string; value: number }>
}

export const statisticsApi = {
  getDashboard: () => {
    return request.get<DashboardStats>('/statistics/dashboard')
  },
  
  getAdminOverview: () => {
    return request.get<AdminOverview>('/statistics/admin/overview')
  },
  
  getAnalysis: () => {
    return request.get<AnalysisData>('/statistics/analysis')
  }
}
