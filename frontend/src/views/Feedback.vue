<template>
  <div class="feedback-page">
    <!-- Hero 区域 -->
    <div class="hero-section">
      <div class="hero-bg"></div>
      <div class="hero-content">
        <div class="hero-icon">
          <svg viewBox="0 0 48 48" fill="none">
            <circle cx="24" cy="24" r="22" fill="rgba(255,255,255,0.15)" stroke="rgba(255,255,255,0.3)" stroke-width="1.5"/>
            <path d="M24 12C24 12 14 19 14 29C14 35.627 18.373 41 24 41C29.627 41 34 35.627 34 29C34 19 24 12 24 12Z" fill="rgba(255,255,255,0.15)" stroke="white" stroke-width="1.5"/>
            <path d="M24 20v10" stroke="white" stroke-width="2" stroke-linecap="round"/>
            <circle cx="24" cy="34" r="1.5" fill="white"/>
          </svg>
        </div>
        <div class="hero-text">
          <h1 class="hero-title">反馈纠错</h1>
          <p class="hero-sub">帮助我们持续优化识别准确率</p>
        </div>
      </div>
    </div>

    <!-- 主体玻璃卡片 -->
    <div class="glass-card main-card" v-loading="loading">
      <!-- 管理员筛选 -->
      <div v-if="isAdmin" class="filter-section">
        <svg class="filter-icon" viewBox="0 0 20 20" fill="currentColor">
          <path fill-rule="evenodd" d="M3 3a1 1 0 011-1h12a1 1 0 011 1v7.5a.5.5 0 01-.5.5H4.5a.5.5 0 01-.5-.5V3zm2 2v5h8V5H5z" clip-rule="evenodd"/>
        </svg>
        <el-select v-model="filterForm.status" placeholder="筛选状态" clearable style="width:160px" @change="fetchFeedbacks">
          <el-option label="待处理" value="pending" />
          <el-option label="已通过" value="approved" />
          <el-option label="已驳回" value="rejected" />
        </el-select>
        <span class="filter-count">{{ pagination.total }} 条反馈</span>
      </div>

      <!-- 表格 -->
      <div class="table-section">
        <div v-if="feedbacks.length > 0" class="table-wrap">
          <table class="feedback-table">
            <thead>
              <tr>
                <th class="col-id">ID</th>
                <th class="col-pred">预测结果</th>
                <th class="col-correct">正确结果</th>
                <th class="col-desc">反馈说明</th>
                <th class="col-status">状态</th>
                <th class="col-time">提交时间</th>
                <th v-if="isAdmin" class="col-op">操作</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="row in feedbacks" :key="row.id" class="feedback-row">
                <td class="col-id"><span class="id-tag">{{ row.id }}</span></td>
                <td class="col-pred">
                  <div class="pred-cell">
                    <svg viewBox="0 0 16 16" fill="currentColor" width="13" height="13" class="pred-icon">
                      <path d="M8 1a7 7 0 100 14A7 7 0 008 1zm0 12.5a5.5 5.5 0 110-11 5.5 5.5 0 010 11zM8 4a.75.75 0 00-.75.75v3.5a.75.75 0 001.5 0v-3.5A.75.75 0 008 4zm0 6a1 1 0 100-2 1 1 0 000 2z"/>
                    </svg>
                    <span>{{ row.predicted_result }}</span>
                  </div>
                </td>
                <td class="col-correct">
                  <span class="correct-tag">{{ row.correct_result }}</span>
                </td>
                <td class="col-desc">
                  <span class="desc-text">{{ row.feedback_content || '—' }}</span>
                </td>
                <td class="col-status">
                  <span class="status-badge" :class="`status-${row.status}`">{{ getStatusText(row.status) }}</span>
                </td>
                <td class="col-time">
                  <span class="time-text">{{ fmtDate(row.create_time) }}</span>
                </td>
                <td v-if="isAdmin" class="col-op" @click.stop>
                  <div class="op-btns">
                    <template v-if="row.status === 'pending'">
                      <button class="op-btn op-approve" @click="handleApprove(row.id)">
                        <svg viewBox="0 0 16 16" fill="currentColor" width="13" height="13">
                          <path d="M13.78 4.22a.75.75 0 010 1.06l-7.25 7.25a.75.75 0 01-1.06 0L2.22 9.28a.75.75 0 011.06-1.06L6 10.94l6.72-6.72a.75.75 0 011.06 0z"/>
                        </svg>
                        通过
                      </button>
                      <button class="op-btn op-reject" @click="handleReject(row.id)">
                        <svg viewBox="0 0 16 16" fill="currentColor" width="13" height="13">
                          <path d="M3.72 3.72a.75.75 0 011.06 0L8 6.94l3.22-3.22a.75.75 0 111.06 1.06L9.06 8l3.22 3.22a.75.75 0 11-1.06 1.06L8 9.06l-3.22 3.22a.75.75 0 01-1.06-1.06L6.94 8 3.72 4.78a.75.75 0 010-1.06z"/>
                        </svg>
                        驳回
                      </button>
                    </template>
                    <button v-else class="op-btn op-delete" @click="handleDelete(row.id)">
                      <svg viewBox="0 0 16 16" fill="currentColor" width="13" height="13">
                        <path d="M5.5 5.5A.5.5 0 016 6v6a.5.5 0 01-1 0V6a.5.5 0 01.5-.5zm2.5 0a.5.5 0 01.5.5v6a.5.5 0 01-1 0V6a.5.5 0 01.5-.5zm3 .5a.5.5 0 00-1 0v6a.5.5 0 001 0V6z"/>
                        <path fill-rule="evenodd" d="M14.5 3a1 1 0 01-1 1H13v9a2 2 0 01-2 2H5a2 2 0 01-2-2V4h-.5a1 1 0 01-1-1V2a1 1 0 011-1H6a1 1 0 011-1h2a1 1 0 011 1h3.5a1 1 0 011 1v1zM4.118 4L4 4.059V13a1 1 0 001 1h6a1 1 0 001-1V4.059L11.882 4H4.118zM2.5 3V2h9v1h-9z"/>
                      </svg>
                      删除
                    </button>
                  </div>
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <div v-else class="empty-state">
          <div class="empty-animation">
            <svg viewBox="0 0 120 100" fill="none" class="empty-svg">
              <circle cx="60" cy="50" r="45" fill="rgba(99,102,241,0.05)" stroke="rgba(99,102,241,0.12)" stroke-width="1.5" stroke-dasharray="5 3"/>
              <rect x="35" y="30" width="50" height="40" rx="6" fill="rgba(99,102,241,0.06)" stroke="rgba(99,102,241,0.2)" stroke-width="1.5" stroke-dasharray="4 3"/>
              <path d="M45 45h30M45 52h20" stroke="#6366f1" stroke-width="1.5" stroke-linecap="round"/>
              <circle cx="85" cy="30" r="8" fill="rgba(99,102,241,0.15)" stroke="#6366f1" stroke-width="1"/>
              <path d="M82 30h6M85 27v6" stroke="#6366f1" stroke-width="1.5" stroke-linecap="round"/>
            </svg>
          </div>
          <h3 class="empty-title">暂无反馈数据</h3>
          <p class="empty-desc">在识别历史中点击"反馈纠错"提交您的意见</p>
        </div>

        <div v-if="pagination.total > 0" class="pagination-row">
          <span class="pagination-info">共 <strong>{{ pagination.total }}</strong> 条反馈</span>
          <el-pagination
            v-model:current-page="pagination.page"
            v-model:page-size="pagination.page_size"
            :total="pagination.total"
            :page-sizes="[10, 20, 50]"
            layout="sizes, prev, pager, next"
            @size-change="fetchFeedbacks"
            @current-change="fetchFeedbacks"
          />
        </div>
      </div>

      <!-- 提示卡片 -->
      <div class="tips-card">
        <div class="tips-icon">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">
            <path d="M13 16h-1v-4h-1m1-4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/>
          </svg>
        </div>
        <div>
          <h4>如何提交反馈</h4>
          <p>如果您认为识别结果不正确，可以在历史记录中点击"详情"，然后点击"反馈纠错"按钮，填写正确的病害名称和您的意见。我们会认真处理每一条反馈，持续优化识别模型。</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { feedbackApi, type FeedbackItem } from '@/api/feedback'
import { useUserStore } from '@/stores/user'

const userStore = useUserStore()
const isAdmin = computed(() => userStore.userInfo?.role === 'admin')
const loading = ref(false)
const feedbacks = ref<FeedbackItem[]>([])
const filterForm = reactive({ status: '' })
const pagination = reactive({ page: 1, page_size: 10, total: 0 })

async function fetchFeedbacks() {
  loading.value = true
  try {
    const res = await feedbackApi.getList({ page: pagination.page, page_size: pagination.page_size, status: filterForm.status || undefined })
    feedbacks.value = res.items; pagination.total = res.total
  } catch { ElMessage.error('获取反馈列表失败') }
  finally { loading.value = false }
}

async function handleApprove(id: number) {
  try { await ElMessageBox.confirm('确定通过这条反馈吗？', '提示', { type: 'info' }); await feedbackApi.updateStatus(id, 'approved'); ElMessage.success('已通过'); fetchFeedbacks() } catch {}
}

async function handleReject(id: number) {
  try { await ElMessageBox.confirm('确定驳回这条反馈吗？', '提示', { type: 'warning' }); await feedbackApi.updateStatus(id, 'rejected'); ElMessage.success('已驳回'); fetchFeedbacks() } catch {}
}

async function handleDelete(id: number) {
  try { await ElMessageBox.confirm('确定删除这条反馈吗？', '提示', { type: 'warning' }); await feedbackApi.delete(id); ElMessage.success('删除成功'); fetchFeedbacks() } catch {}
}

function getStatusText(s: string) { if (s === 'approved') return '已通过'; if (s === 'rejected') return '已驳回'; return '待处理' }
function fmtDate(d: string) { return new Date(d).toLocaleString('zh-CN') }

onMounted(() => { fetchFeedbacks() })
</script>

<style scoped>
.feedback-page { display: flex; flex-direction: column; gap: 20px; padding-bottom: 32px; }

/* ===== Hero ===== */
.hero-section { position: relative; border-radius: 20px; overflow: hidden; background: linear-gradient(135deg, #312e81 0%, #4338ca 40%, #6366f1 100%); }
.hero-bg { position: absolute; inset: 0; background: radial-gradient(ellipse at 80% 20%, rgba(255,255,255,0.08) 0%, transparent 60%), radial-gradient(ellipse at 20% 80%, rgba(99,102,241,0.3) 0%, transparent 50%); }
.hero-content { position: relative; z-index: 1; padding: 20px 24px; display: flex; align-items: center; gap: 16px; }
.hero-icon { flex-shrink: 0; width: 48px; height: 48px; }
.hero-icon svg { width: 100%; height: 100%; }
.hero-text { flex: 1; display: flex; flex-direction: column; gap: 3px; }
.hero-title { font-size: 20px; font-weight: 800; color: white; margin: 0 0 3px; }
.hero-sub { font-size: 13px; color: rgba(255,255,255,0.65); margin: 0; }

/* ===== 玻璃卡片 ===== */
.glass-card { background: white; border-radius: 20px; border: 1px solid rgba(241,245,249,0.8); box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 16px rgba(0,0,0,0.04); overflow: hidden; }
.main-card { padding: 0; position: relative; }

/* ===== 筛选区 ===== */
.filter-section {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 14px 20px;
  border-bottom: 1px solid #f1f5f9;
  background: #fafbfc;
}
.filter-icon { width: 16px; height: 16px; color: #94a3b8; flex-shrink: 0; }
.filter-count { font-size: 12px; color: #94a3b8; margin-left: auto; }

/* ===== 表格 ===== */
.table-section { padding: 0; }
.table-wrap { overflow-x: auto; }
.feedback-table { width: 100%; border-collapse: collapse; font-size: 14px; }
.feedback-table thead tr { background: #f8fafc; }
.feedback-table th {
  padding: 12px 16px;
  text-align: left;
  font-size: 12px;
  font-weight: 700;
  color: #64748b;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  border-bottom: 1px solid #f1f5f9;
  white-space: nowrap;
}
.feedback-row { border-bottom: 1px solid #f8fafc; transition: background 0.15s; }
.feedback-row:hover { background: #fafbfc; }
.feedback-row:last-child { border-bottom: none; }
.feedback-table td { padding: 14px 16px; vertical-align: middle; }

.col-id { width: 60px; }
.col-pred { width: 140px; }
.col-correct { width: 140px; }
.col-status { width: 100px; }
.col-time { width: 150px; }
.col-op { width: 160px; }

.id-tag { font-size: 11px; font-weight: 700; color: #94a3b8; }
.pred-cell { display: flex; align-items: center; gap: 6px; }
.pred-icon { color: #94a3b8; flex-shrink: 0; }
.pred-cell span { font-size: 13px; color: #64748b; }
.correct-tag { font-size: 12px; font-weight: 600; background: rgba(16,185,129,0.1); color: #059669; padding: 3px 10px; border-radius: 20px; }
.desc-text { font-size: 13px; color: #64748b; max-width: 200px; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.status-badge {
  font-size: 12px;
  font-weight: 600;
  padding: 4px 12px;
  border-radius: 20px;
  white-space: nowrap;
  display: inline-block;
  line-height: 1.5;
  min-width: 56px;
  text-align: center;
}
.status-badge.status-pending { background: rgba(245,158,11,0.1); color: #f59e0b; }
.status-badge.status-approved { background: rgba(16,185,129,0.1); color: #10b981; }
.status-badge.status-rejected { background: rgba(239,68,68,0.1); color: #ef4444; }
.time-text { font-size: 12px; color: #94a3b8; }

.op-btns { display: flex; align-items: center; gap: 6px; flex-wrap: nowrap; white-space: nowrap; }
.op-btn {
  display: flex;
  align-items: center;
  gap: 5px;
  font-size: 12px;
  font-weight: 600;
  padding: 5px 10px;
  border-radius: 8px;
  border: 1px solid;
  background: transparent;
  cursor: pointer;
  transition: all 0.2s;
  white-space: nowrap;
}
.op-approve { color: #10b981; border-color: rgba(16,185,129,0.3); }
.op-approve:hover { background: rgba(16,185,129,0.08); }
.op-reject { color: #ef4444; border-color: rgba(239,68,68,0.3); }
.op-reject:hover { background: rgba(239,68,68,0.08); }
.op-delete { color: #ef4444; border-color: rgba(239,68,68,0.3); }
.op-delete:hover { background: rgba(239,68,68,0.08); }

/* ===== 空状态 ===== */
.empty-state { display: flex; flex-direction: column; align-items: center; text-align: center; padding: 60px 32px; }
.empty-animation { width: 120px; height: 100px; margin-bottom: 20px; }
.empty-svg { width: 100%; height: 100%; }
.empty-title { font-size: 18px; font-weight: 700; color: #0f172a; margin: 0 0 8px; }
.empty-desc { font-size: 14px; color: #94a3b8; margin: 0; line-height: 1.6; }

/* ===== 分页 ===== */
.pagination-row { display: flex; align-items: center; justify-content: space-between; padding: 16px 20px; border-top: 1px solid #f1f5f9; }
.pagination-info { font-size: 13px; color: #64748b; }
.pagination-info strong { color: #1e293b; font-weight: 700; }

/* ===== 提示卡片 ===== */
.tips-card {
  background: rgba(99,102,241,0.04);
  border-top: 1px solid rgba(99,102,241,0.1);
  padding: 16px 24px;
  display: flex;
  gap: 14px;
  align-items: flex-start;
}
.tips-icon {
  width: 38px;
  height: 38px;
  background: rgba(99,102,241,0.1);
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #6366f1;
  flex-shrink: 0;
}
.tips-icon svg { width: 20px; height: 20px; }
.tips-card h4 { font-size: 14px; font-weight: 600; color: #3730a3; margin: 0 0 6px; }
.tips-card p { font-size: 13px; color: #4338ca; line-height: 1.7; margin: 0; }
</style>
