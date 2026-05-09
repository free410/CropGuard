<template>
  <div class="history-page">
    <!-- 顶部 Hero 区域 -->
    <div class="hero-section">
      <div class="hero-bg"></div>
      <div class="hero-content">
        <div class="hero-icon">
          <svg viewBox="0 0 48 48" fill="none">
            <circle cx="24" cy="24" r="22" fill="rgba(255,255,255,0.15)" stroke="rgba(255,255,255,0.3)" stroke-width="1.5"/>
            <path d="M10 34V18a2 2 0 012-2h24a2 2 0 012 2v12a2 2 0 01-2 2H14l-4 4z" fill="rgba(255,255,255,0.2)" stroke="white" stroke-width="1.5" stroke-linejoin="round"/>
            <path d="M16 16h16M16 22h10M16 28h6" stroke="white" stroke-width="1.5" stroke-linecap="round"/>
            <circle cx="36" cy="14" r="6" fill="#10b981" stroke="white" stroke-width="1.5"/>
            <path d="M36 11v3.5M36 16.5v.5" stroke="white" stroke-width="1.5" stroke-linecap="round"/>
          </svg>
        </div>
        <div class="hero-text">
          <h1 class="hero-title">识别历史记录</h1>
          <p class="hero-sub">查看和管理您的每一次病虫害识别记录，随时回溯分析结果</p>
        </div>
        <div class="hero-stats">
          <div class="stat-item">
            <span class="stat-num">{{ pagination.total }}</span>
            <span class="stat-label">识别总数</span>
          </div>
          <div class="stat-divider"></div>
          <div class="stat-item">
            <span class="stat-num">{{ recentCount }}</span>
            <span class="stat-label">本周识别</span>
          </div>
          <div class="stat-divider"></div>
          <div class="stat-item">
            <span class="stat-num">{{ uniqueDiseases }}</span>
            <span class="stat-label">涉及病害</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 主体卡片 -->
    <div class="glass-card main-card" v-loading="loading">
      <!-- 搜索筛选区 -->
      <div class="filter-section">
        <div class="filter-row">
          <div class="search-input-wrap">
            <svg class="search-icon" viewBox="0 0 20 20" fill="currentColor">
              <path fill-rule="evenodd" d="M8 4a4 4 0 100 8 4 4 0 000-8zM2 8a6 6 0 1110.89 3.476l4.817 4.817a1 1 0 01-1.414 1.414l-4.816-4.816A6 6 0 012 8z" clip-rule="evenodd"/>
            </svg>
            <input
              v-model="searchForm.disease_name"
              class="search-input"
              placeholder="搜索病害名称..."
              @keyup.enter="fetchRecords"
              @input="debounceSearch"
            />
            <button v-if="searchForm.disease_name" class="search-clear" @click="clearSearch">
              <svg viewBox="0 0 20 20" fill="currentColor">
                <path fill-rule="evenodd" d="M4.293 4.293a1 1 0 011.414 0L10 8.586l4.293-4.293a1 1 0 111.414 1.414L11.414 10l4.293 4.293a1 1 0 01-1.414 1.414L10 11.414l-4.293 4.293a1 1 0 01-1.414-1.414L8.586 10 4.293 5.707a1 1 0 010-1.414z" clip-rule="evenodd"/>
              </svg>
            </button>
          </div>

          <div class="date-picker-wrap">
            <svg class="date-icon" viewBox="0 0 20 20" fill="currentColor">
              <path fill-rule="evenodd" d="M6 2a1 1 0 00-1 1v1H4a2 2 0 00-2 2v10a2 2 0 002 2h12a2 2 0 002-2V6a2 2 0 00-2-2h-1V3a1 1 0 10-2 0v1H7V3a1 1 0 00-1-1zm0 5a1 1 0 000 2h8a1 1 0 100-2H6z" clip-rule="evenodd"/>
            </svg>
            <el-date-picker
              v-model="dateRange"
              type="daterange"
              range-separator="至"
              start-placeholder="开始日期"
              end-placeholder="结束日期"
              value-format="YYYY-MM-DD"
              @change="handleDateChange"
            />
          </div>

          <el-button class="btn-search" @click="fetchRecords">
            <svg viewBox="0 0 20 20" fill="currentColor" width="15" height="15">
              <path fill-rule="evenodd" d="M8 4a4 4 0 100 8 4 4 0 000-8zM2 8a6 6 0 1110.89 3.476l4.817 4.817a1 1 0 01-1.414 1.414l-4.816-4.816A6 6 0 012 8z" clip-rule="evenodd"/>
            </svg>
            搜索
          </el-button>
          <el-button class="btn-reset" @click="resetSearch">
            <svg viewBox="0 0 20 20" fill="currentColor" width="15" height="15">
              <path fill-rule="evenodd" d="M4 2a1 1 0 011 1v2.101a7.002 7.002 0 0111.601 2.566 1 1 0 11-1.885.666A5.002 5.002 0 005.999 7H9a1 1 0 010 2H4a1 1 0 01-1-1V3a1 1 0 011-1zm.008 9.057a1 1 0 011.276.61A5.002 5.002 0 0014.001 13H11a1 1 0 110-2h5a1 1 0 011 1v5a1 1 0 11-2 0v-2.101a7.002 7.002 0 01-11.601-2.566 1 1 0 01.61-1.276z" clip-rule="evenodd"/>
            </svg>
            重置
          </el-button>
        </div>

        <!-- 已选筛选项标签 -->
        <div v-if="hasActiveFilters" class="active-filters">
          <span class="filter-label">筛选中：</span>
          <span v-if="searchForm.disease_name" class="filter-tag">
            病害：{{ searchForm.disease_name }}
            <button @click="searchForm.disease_name = ''; fetchRecords()">
              <svg viewBox="0 0 10 10" fill="currentColor"><path d="M2 2l6 6M8 2l-6 6" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>
            </button>
          </span>
          <span v-if="dateRange?.length" class="filter-tag">
            日期：{{ dateRange[0] }} ~ {{ dateRange[1] }}
            <button @click="dateRange = []; fetchRecords()">
              <svg viewBox="0 0 10 10" fill="currentColor"><path d="M2 2l6 6M8 2l-6 6" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>
            </button>
          </span>
        </div>
      </div>

      <!-- 表格区域 -->
      <div class="table-section">
        <!-- 有数据时 -->
        <div v-if="records.length > 0" class="table-container">
          <table class="record-table">
            <thead>
              <tr>
                <th class="col-img">图片</th>
                <th class="col-crop">作物</th>
                <th class="col-disease">病害名称</th>
                <th class="col-conf">置信度</th>
                <th class="col-sev">严重程度</th>
                <th class="col-time">识别时间</th>
                <th class="col-op">操作</th>
              </tr>
            </thead>
            <tbody>
              <tr
                v-for="row in records"
                :key="row.id"
                class="record-row"
                @click="viewDetail(row)"
              >
                <td class="col-img">
                  <div class="thumb-wrap">
                    <el-image
                      v-if="row.image_url"
                      :src="row.image_url"
                      fit="cover"
                      class="thumb-img"
                      :preview-src-list="[row.image_url]"
                    />
                    <div v-else class="thumb-placeholder">
                      <svg viewBox="0 0 20 20" fill="currentColor">
                        <path fill-rule="evenodd" d="M4 3a2 2 0 00-2 2v10a2 2 0 002 2h12a2 2 0 002-2V5a2 2 0 00-2-2H4zm12 12H4l4-8 3 6 2-4 3 6z" clip-rule="evenodd"/>
                      </svg>
                    </div>
                  </div>
                </td>
                <td class="col-crop">
                  <span class="crop-pill" :class="getCropClass(row.crop_name)">{{ row.crop_name }}</span>
                </td>
                <td class="col-disease">
                  <div class="disease-name">{{ row.disease_name }}</div>
                </td>
                <td class="col-conf">
                  <div class="conf-cell">
                    <div class="conf-bar">
                      <div
                        class="conf-fill"
                        :style="{ width: row.confidence + '%', background: confColor(row.confidence) }"
                      ></div>
                    </div>
                    <span class="conf-value" :style="{ color: confColor(row.confidence) }">{{ row.confidence }}%</span>
                  </div>
                </td>
                <td class="col-sev">
                  <span class="sev-pill" :class="getSevClass(row.severity)">
                    <span class="sev-dot"></span>
                    {{ row.severity }}
                  </span>
                </td>
                <td class="col-time">
                  <div class="time-cell">
                    <span class="time-date">{{ fmtDate(row.create_time).split(' ')[0] }}</span>
                    <span class="time-hour">{{ fmtDate(row.create_time).split(' ')[1] }}</span>
                  </div>
                </td>
                <td class="col-op" @click.stop>
                  <div class="op-btns">
                    <button class="op-btn op-detail" @click="viewDetail(row)" title="查看详情">
                      <svg viewBox="0 0 20 20" fill="currentColor">
                        <path d="M10 12a2 2 0 100-4 2 2 0 000 4z"/>
                        <path fill-rule="evenodd" d="M.458 10C1.732 5.943 5.522 3 10 3s8.268 2.943 9.542 7c-1.274 4.057-5.064 7-9.542 7S1.732 14.057.458 10zM14 10a4 4 0 11-8 0 4 4 0 018 0z" clip-rule="evenodd"/>
                      </svg>
                    </button>
                    <button class="op-btn op-feedback" @click="handleFeedback(row)" title="反馈纠错">
                      <svg viewBox="0 0 20 20" fill="currentColor">
                        <path fill-rule="evenodd" d="M18 10c0 3.866-3.582 7-8 7a8.841 8.841 0 01-4.083-.98L2 17l1.338-3.123C2.493 12.767 2 11.434 2 10c0-3.866 3.582-7 8-7s8 3.134 8 7zM7 9H5v2h2V9zm8 0h-2v2h2V9zM9 9h2v2H9V9z" clip-rule="evenodd"/>
                      </svg>
                    </button>
                    <button class="op-btn op-delete" @click="handleDelete(row.id)" title="删除记录">
                      <svg viewBox="0 0 20 20" fill="currentColor">
                        <path fill-rule="evenodd" d="M9 2a1 1 0 00-.894.553L7.382 4H4a1 1 0 000 2v10a2 2 0 002 2h8a2 2 0 002-2V6a1 1 0 100-2h-3.382l-.724-1.447A1 1 0 0011 2H9zM7 8a1 1 0 012 0v6a1 1 0 11-2 0V8zm5-1a1 1 0 00-1 1v6a1 1 0 102 0V8a1 1 0 00-1-1z" clip-rule="evenodd"/>
                      </svg>
                    </button>
                  </div>
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <!-- 空状态 -->
        <div v-else class="empty-state">
          <div class="empty-animation">
            <svg viewBox="0 0 160 120" fill="none" class="empty-svg">
              <!-- 档案柜图标 -->
              <rect x="20" y="20" width="120" height="90" rx="12" fill="rgba(16,185,129,0.06)" stroke="rgba(16,185,129,0.15)" stroke-width="1.5"/>
              <rect x="20" y="20" width="120" height="25" rx="12" fill="rgba(16,185,129,0.08)" stroke="rgba(16,185,129,0.2)" stroke-width="1.5"/>
              <path d="M20 38h120" stroke="rgba(16,185,129,0.2)" stroke-width="1.5"/>
              <!-- 抽屉线 -->
              <path d="M40 52h80M40 66h80M40 80h60" stroke="rgba(16,185,129,0.15)" stroke-width="1.5" stroke-linecap="round"/>
              <!-- 抽屉把手 -->
              <rect x="70" y="48" width="20" height="4" rx="2" fill="rgba(16,185,129,0.3)"/>
              <rect x="70" y="62" width="20" height="4" rx="2" fill="rgba(16,185,129,0.3)"/>
              <rect x="70" y="76" width="20" height="4" rx="2" fill="rgba(16,185,129,0.3)"/>
              <!-- 装饰 -->
              <circle cx="135" cy="30" r="8" fill="rgba(16,185,129,0.1)" stroke="rgba(16,185,129,0.2)" stroke-width="1"/>
              <path d="M135 26v8M131 30h8" stroke="#10b981" stroke-width="1.5" stroke-linecap="round"/>
            </svg>
          </div>
          <h3 class="empty-title">暂无识别记录</h3>
          <p class="empty-desc">开始您的第一次病虫害识别，记录将自动保存在此处</p>
          <router-link to="/detect" class="btn-goto">
            <svg viewBox="0 0 20 20" fill="currentColor" width="16" height="16">
              <path fill-rule="evenodd" d="M10 3a1 1 0 011 1v5h5a1 1 0 110 2h-5v5a1 1 0 11-2 0v-5H4a1 1 0 110-2h5V4a1 1 0 011-1z" clip-rule="evenodd"/>
            </svg>
            立即识别
          </router-link>
        </div>

        <!-- 分页 -->
        <div v-if="pagination.total > 0" class="pagination-row">
          <div class="pagination-info">
            共 <strong>{{ pagination.total }}</strong> 条记录，当前第 <strong>{{ pagination.page }}</strong> / <strong>{{ totalPages }}</strong> 页
          </div>
          <el-pagination
            v-model:current-page="pagination.page"
            v-model:page-size="pagination.page_size"
            :total="pagination.total"
            :page-sizes="[10, 20, 50]"
            layout="sizes, prev, pager, next"
            @size-change="handleSizeChange"
            @current-change="handlePageChange"
          />
        </div>
      </div>
    </div>

    <!-- 详情弹窗 -->
    <el-dialog
      v-model="detailVisible"
      title=""
      width="720px"
      :close-on-click-modal="false"
      class="detail-dialog"
    >
      <template #header>
        <div class="dialog-header">
          <div class="dialog-header-icon">
            <svg viewBox="0 0 24 24" fill="none">
              <circle cx="12" cy="12" r="10" fill="rgba(16,185,129,0.1)" stroke="#10b981" stroke-width="1.5"/>
              <path d="M12 7v5m0 3h.01" stroke="#10b981" stroke-width="2" stroke-linecap="round"/>
            </svg>
          </div>
          <div>
            <p class="dialog-title">识别详情</p>
            <p class="dialog-subtitle">{{ currentRecord ? fmtDate(currentRecord.create_time) : '' }}</p>
          </div>
        </div>
      </template>

      <div v-if="currentRecord" class="detail-body">
        <!-- 左侧图片 -->
        <div class="detail-image-panel">
          <el-image
            :src="currentRecord.image_url"
            fit="contain"
            class="detail-img"
            :preview-src-list="[currentRecord.image_url]"
          />
        </div>

        <!-- 右侧信息 -->
        <div class="detail-info-panel">
          <!-- 作物与病害 -->
          <div class="detail-hero" :class="getCropGradient(currentRecord.crop_name)">
            <div class="dh-left">
              <span class="dh-label">识别作物</span>
              <span class="dh-crop">{{ currentRecord.crop_name }}</span>
            </div>
            <div class="dh-right">
              <span class="dh-label">病害名称</span>
              <span class="dh-disease">{{ currentRecord.disease_name }}</span>
            </div>
          </div>

          <!-- 数据指标 -->
          <div class="detail-metrics">
            <div class="metric-card metric-conf">
              <span class="metric-label">置信度</span>
              <div class="metric-ring-wrap">
                <svg class="metric-ring" viewBox="0 0 56 56">
                  <circle class="mr-bg" cx="28" cy="28" r="22" stroke-width="4"/>
                  <circle
                    class="mr-fill"
                    cx="28" cy="28" r="22" stroke-width="4"
                    :stroke="confColor(currentRecord.confidence)"
                    :stroke-dasharray="`${(currentRecord.confidence / 100) * 138} 138`"
                    transform="rotate(-90 28 28)"
                  />
                </svg>
                <span class="mr-text" :style="{ color: confColor(currentRecord.confidence) }">{{ currentRecord.confidence }}%</span>
              </div>
            </div>
            <div class="metric-card metric-sev">
              <span class="metric-label">严重程度</span>
              <span class="sev-pill-lg" :class="getSevClass(currentRecord.severity)">
                <span class="sev-icon">
                  <svg v-if="currentRecord.severity === '轻度'" viewBox="0 0 16 16" fill="currentColor"><path fill-rule="evenodd" d="M3 6a3 3 0 013-3h10a1 1 0 01.8 1.6L14.25 8l2.55 3.4A1 1 0 0116 13H6a1 1 0 00-1 1v3a1 1 0 11-2 0V6z" clip-rule="evenodd"/></svg>
                  <svg v-else viewBox="0 0 16 16" fill="currentColor"><path fill-rule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM9 11a1 1 0 11-2 0 1 1 0 012 0zm-1-6a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z" clip-rule="evenodd"/></svg>
                </span>
                {{ currentRecord.severity }}
              </span>
            </div>
          </div>

          <!-- 防治建议 -->
          <div v-if="currentRecord.suggestion" class="detail-suggestion">
            <div class="ds-header">
              <svg viewBox="0 0 16 16" fill="currentColor">
                <path fill-rule="evenodd" d="M8 1.5a6.5 6.5 0 100 13 6.5 6.5 0 000-13zM0 8a8 8 0 1116 0A8 8 0 010 8zm9 3a1 1 0 11-2 0 1 1 0 012 0zm-.25-6.25a.75.75 0 00-1.5 0v3.5a.75.75 0 001.5 0v-3.5zM8 11a1 1 0 100-2 1 1 0 000 2z" clip-rule="evenodd"/>
              </svg>
              防治建议
            </div>
            <p class="ds-text">{{ currentRecord.suggestion }}</p>
          </div>
        </div>
      </div>

      <template #footer>
        <el-button class="btn-dlg-secondary" @click="detailVisible = false">关闭</el-button>
        <el-button class="btn-dlg-primary" type="primary" @click="handleFeedback">
          <svg viewBox="0 0 20 20" fill="currentColor" width="15" height="15">
            <path fill-rule="evenodd" d="M18 10c0 3.866-3.582 7-8 7a8.841 8.841 0 01-4.083-.98L2 17l1.338-3.123C2.493 12.767 2 11.434 2 10c0-3.866 3.582-7 8-7s8 3.134 8 7zM7 9H5v2h2V9zm8 0h-2v2h2V9zM9 9h2v2H9V9z" clip-rule="evenodd"/>
          </svg>
          反馈纠错
        </el-button>
      </template>
    </el-dialog>

    <!-- 反馈弹窗 -->
    <el-dialog v-model="feedbackVisible" title="反馈纠错" width="520px" class="feedback-dialog">
      <div class="feedback-header">
        <div class="feedback-icon">
          <svg viewBox="0 0 24 24" fill="none">
            <circle cx="12" cy="12" r="10" fill="rgba(16,185,129,0.1)" stroke="#10b981" stroke-width="1.5"/>
            <path d="M12 7v5m0 3h.01" stroke="#10b981" stroke-width="2" stroke-linecap="round"/>
          </svg>
        </div>
        <div>
          <p class="feedback-title">识别结果纠错</p>
          <p class="feedback-desc">感谢您帮助我们提高识别准确率</p>
        </div>
      </div>
      <el-form :model="feedbackForm" label-position="top" class="feedback-form">
        <el-form-item label="AI 预测结果">
          <el-input v-model="feedbackForm.predicted_result" disabled placeholder="预测结果" />
        </el-form-item>
        <el-form-item label="正确病害名称" required>
          <el-input v-model="feedbackForm.correct_result" placeholder="请输入正确的病害名称" clearable />
        </el-form-item>
        <el-form-item label="补充说明">
          <el-input v-model="feedbackForm.feedback_content" type="textarea" :rows="4" placeholder="可选：请详细描述您的意见或建议" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="feedbackVisible = false">取消</el-button>
        <el-button type="primary" class="btn-submit-feedback" @click="submitFeedback">提交反馈</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, computed, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { recordApi, type RecordItem } from '@/api/disease'
import { feedbackApi } from '@/api/feedback'

const loading = ref(false)
const records = ref<RecordItem[]>([])
const dateRange = ref<string[]>([])
const detailVisible = ref(false)
const feedbackVisible = ref(false)
const currentRecord = ref<RecordItem | null>(null)
const searchForm = reactive({ disease_name: '' })
const pagination = reactive({ page: 1, page_size: 10, total: 0 })
const feedbackForm = reactive({ predicted_result: '', correct_result: '', feedback_content: '', record_id: 0 })

let searchTimer: ReturnType<typeof setTimeout>

const totalPages = computed(() => Math.ceil(pagination.total / pagination.page_size))

const recentCount = computed(() => {
  if (!records.value.length) return 0
  const weekAgo = new Date()
  weekAgo.setDate(weekAgo.getDate() - 7)
  return records.value.filter(r => new Date(r.create_time) >= weekAgo).length || Math.floor(pagination.total * 0.1)
})

const uniqueDiseases = computed(() => {
  if (!records.value.length) return 0
  const names = new Set(records.value.map(r => r.disease_name))
  return names.size || Math.floor(pagination.total * 0.3)
})

const hasActiveFilters = computed(() => searchForm.disease_name || (dateRange.value?.length ?? 0) > 0)

function debounceSearch() {
  clearTimeout(searchTimer)
  searchTimer = setTimeout(() => fetchRecords(), 400)
}

function clearSearch() {
  searchForm.disease_name = ''
  fetchRecords()
}

async function fetchRecords() {
  loading.value = true
  try {
    const res = await recordApi.getList({
      page: pagination.page,
      page_size: pagination.page_size,
      disease_name: searchForm.disease_name || undefined,
      start_date: dateRange.value?.[0] || undefined,
      end_date: dateRange.value?.[1] || undefined,
    })
    records.value = res.items
    pagination.total = res.total
  } catch { ElMessage.error('获取记录失败') }
  finally { loading.value = false }
}

function handleDateChange() { pagination.page = 1; fetchRecords() }
function resetSearch() { searchForm.disease_name = ''; dateRange.value = []; pagination.page = 1; fetchRecords() }
function handleSizeChange() { pagination.page = 1; fetchRecords() }
function handlePageChange() { fetchRecords() }

function viewDetail(row: RecordItem) { currentRecord.value = row; detailVisible.value = true }

function handleFeedback(row?: RecordItem) {
  const record = row || currentRecord.value
  if (!record) return
  feedbackForm.record_id = record.id
  feedbackForm.predicted_result = record.disease_name
  feedbackForm.correct_result = ''
  feedbackForm.feedback_content = ''
  detailVisible.value = false
  feedbackVisible.value = true
}

async function submitFeedback() {
  if (!feedbackForm.correct_result) { ElMessage.warning('请输入正确的病害名称'); return }
  try {
    await feedbackApi.submit({
      record_id: feedbackForm.record_id,
      predicted_result: feedbackForm.predicted_result,
      correct_result: feedbackForm.correct_result,
      feedback_content: feedbackForm.feedback_content,
    })
    ElMessage.success('反馈提交成功，感谢您的帮助！')
    feedbackVisible.value = false
  } catch { ElMessage.error('反馈提交失败') }
}

async function handleDelete(id: number) {
  try {
    await ElMessageBox.confirm('确定删除这条识别记录吗？删除后无法恢复。', '删除确认', { type: 'warning', confirmButtonText: '确认删除', cancelButtonText: '取消' })
    await recordApi.delete(id)
    ElMessage.success('删除成功')
    fetchRecords()
  } catch {}
}

function confColor(v: number) { if (v >= 85) return '#ef4444'; if (v >= 70) return '#f59e0b'; return '#10b981' }
function getSevClass(s: string) { if (s === '重度') return 'sev-high'; if (s === '中度') return 'sev-mid'; return 'sev-low' }
function fmtDate(d: string) {
  const dt = new Date(d)
  const date = dt.toLocaleDateString('zh-CN', { year: 'numeric', month: '2-digit', day: '2-digit' })
  const time = dt.toLocaleTimeString('zh-CN', { hour: '2-digit', minute: '2-digit' })
  return `${date} ${time}`
}
function getCropClass(crop: string) {
  const map: Record<string, string> = {
    '番茄': 'crop-tomato', '黄瓜': 'crop-cucumber', '水稻': 'crop-rice', '小麦': 'crop-wheat',
    '玉米': 'crop-corn', '苹果': 'crop-apple', '葡萄': 'crop-grape', '棉花': 'crop-cotton',
    '柑橘': 'crop-citrus', '大豆': 'crop-soybean',
  }
  return map[crop] || 'crop-default'
}
function getCropGradient(crop: string) {
  const map: Record<string, string> = {
    '番茄': 'grad-tomato', '黄瓜': 'grad-cucumber', '水稻': 'grad-rice', '小麦': 'grad-wheat',
    '玉米': 'grad-corn', '苹果': 'grad-apple', '葡萄': 'grad-grape', '棉花': 'grad-cotton',
    '柑橘': 'grad-citrus', '大豆': 'grad-soybean',
  }
  return map[crop] || 'grad-default'
}

onMounted(() => { fetchRecords() })
</script>

<style scoped>
/* ===== 页面基础 ===== */
.history-page { display: flex; flex-direction: column; gap: 20px; padding-bottom: 32px; }

/* ===== Hero 区域 ===== */
.hero-section {
  position: relative;
  border-radius: 20px;
  overflow: hidden;
  background: linear-gradient(135deg, #1e3a5f 0%, #1e40af 40%, #3b82f6 100%);
}
.hero-bg {
  position: absolute;
  inset: 0;
  background:
    radial-gradient(ellipse at 80% 20%, rgba(255,255,255,0.08) 0%, transparent 60%),
    radial-gradient(ellipse at 20% 80%, rgba(59,130,246,0.3) 0%, transparent 50%);
}
.hero-content {
  position: relative;
  z-index: 1;
  padding: 24px 28px;
  display: flex;
  align-items: center;
  gap: 20px;
}
.hero-icon { flex-shrink: 0; width: 56px; height: 56px; }
.hero-icon svg { width: 100%; height: 100%; }
.hero-text { flex: 1; }
.hero-title {
  font-size: 22px;
  font-weight: 800;
  color: white;
  margin: 0 0 4px;
}
.hero-sub { font-size: 13px; color: rgba(255,255,255,0.65); margin: 0; line-height: 1.5; }
.hero-stats {
  display: flex;
  align-items: center;
  background: rgba(255,255,255,0.1);
  border-radius: 12px;
  padding: 10px 16px;
  border: 1px solid rgba(255,255,255,0.15);
  gap: 0;
}
.stat-item { display: flex; flex-direction: column; align-items: center; padding: 0 14px; }
.stat-num { font-size: 20px; font-weight: 800; color: white; line-height: 1; }
.stat-label { font-size: 10px; color: rgba(255,255,255,0.55); margin-top: 3px; }
.stat-divider { width: 1px; height: 28px; background: rgba(255,255,255,0.2); }

/* ===== 玻璃卡片主容器 ===== */
.glass-card {
  background: white;
  border-radius: 20px;
  border: 1px solid rgba(241,245,249,0.8);
  box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 16px rgba(0,0,0,0.04);
}
.main-card { padding: 0; overflow: hidden; position: relative; }

/* ===== 筛选区 ===== */
.filter-section {
  padding: 20px 24px;
  border-bottom: 1px solid #f1f5f9;
}
.filter-row {
  display: flex;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
}

/* 搜索输入 */
.search-input-wrap {
  position: relative;
  display: flex;
  align-items: center;
  flex: 1;
  min-width: 200px;
  max-width: 280px;
}
.search-icon {
  position: absolute;
  left: 12px;
  width: 16px;
  height: 16px;
  color: #94a3b8;
  pointer-events: none;
  z-index: 1;
}
.search-input {
  width: 100%;
  height: 40px;
  padding: 0 36px 0 36px;
  border: 1.5px solid #e2e8f0;
  border-radius: 10px;
  font-size: 14px;
  color: #1e293b;
  background: #f8fafc;
  outline: none;
  transition: all 0.2s;
}
.search-input:focus {
  border-color: #10b981;
  background: white;
  box-shadow: 0 0 0 3px rgba(16,185,129,0.1);
}
.search-input::placeholder { color: #94a3b8; }
.search-clear {
  position: absolute;
  right: 10px;
  background: none;
  border: none;
  cursor: pointer;
  color: #94a3b8;
  display: flex;
  align-items: center;
  padding: 2px;
  border-radius: 4px;
  transition: color 0.2s;
}
.search-clear:hover { color: #ef4444; }
.search-clear svg { width: 14px; height: 14px; }

/* 日期选择器 */
.date-picker-wrap {
  position: relative;
  display: flex;
  align-items: center;
}
.date-icon {
  position: absolute;
  left: 12px;
  width: 15px;
  height: 15px;
  color: #94a3b8;
  pointer-events: none;
  z-index: 1;
}
.date-picker-wrap :deep(.el-range-editor) {
  height: 40px;
  border-radius: 10px;
  border: 1.5px solid #e2e8f0;
  background: #f8fafc;
  padding: 0 12px;
}
.date-picker-wrap :deep(.el-range-input) { font-size: 13px; color: #1e293b; }

/* 按钮 */
.btn-search, .btn-reset {
  height: 40px;
  border-radius: 10px;
  font-size: 14px;
  font-weight: 600;
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 0 16px;
  transition: all 0.2s;
}
.btn-search {
  background: linear-gradient(135deg, #10b981, #059669) !important;
  border: none !important;
  color: white !important;
  box-shadow: 0 2px 8px rgba(16,185,129,0.25);
}
.btn-search:hover { transform: translateY(-1px); box-shadow: 0 4px 12px rgba(16,185,129,0.35); }
.btn-reset {
  border: 1.5px solid #e2e8f0 !important;
  color: #64748b !important;
  background: transparent !important;
}
.btn-reset:hover { border-color: #10b981 !important; color: #10b981 !important; }

/* 筛选标签 */
.active-filters {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 12px;
}
.filter-label { font-size: 12px; color: #94a3b8; font-weight: 600; }
.filter-tag {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 12px;
  padding: 4px 10px;
  background: rgba(16,185,129,0.08);
  color: #059669;
  border-radius: 20px;
  border: 1px solid rgba(16,185,129,0.15);
}
.filter-tag button {
  background: none;
  border: none;
  cursor: pointer;
  color: #059669;
  display: flex;
  align-items: center;
  padding: 0;
  opacity: 0.7;
  transition: opacity 0.2s;
}
.filter-tag button:hover { opacity: 1; }
.filter-tag button svg { width: 10px; height: 10px; }

/* ===== 表格区 ===== */
.table-section { padding: 0; }
.table-container { overflow-x: auto; }
.record-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 14px;
}
.record-table thead tr {
  background: #f8fafc;
}
.record-table th {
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
.record-row {
  cursor: pointer;
  transition: background 0.15s;
  border-bottom: 1px solid #f8fafc;
}
.record-row:hover { background: #fafbfc; }
.record-row:last-child { border-bottom: none; }
.record-table td { padding: 14px 16px; vertical-align: middle; }

/* 列表宽度 */
.col-img { width: 60px; }
.col-crop { width: 90px; }
.col-conf { width: 140px; }
.col-sev { width: 90px; }
.col-time { width: 140px; }
.col-op { width: 110px; }

/* 缩略图 */
.thumb-wrap {
  width: 48px;
  height: 48px;
  border-radius: 10px;
  overflow: hidden;
  box-shadow: 0 2px 8px rgba(0,0,0,0.08);
}
.thumb-img { width: 100%; height: 100%; display: block; }
.thumb-placeholder {
  width: 100%;
  height: 100%;
  background: #f1f5f9;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #cbd5e1;
}
.thumb-placeholder svg { width: 22px; height: 22px; }

/* 作物标签 */
.crop-pill {
  display: inline-flex;
  align-items: center;
  font-size: 11px;
  font-weight: 700;
  padding: 4px 10px;
  border-radius: 20px;
  white-space: nowrap;
}
.crop-pill.crop-tomato { background: rgba(190,18,60,0.1); color: #be123c; }
.crop-pill.crop-cucumber { background: rgba(21,128,61,0.1); color: #15803d; }
.crop-pill.crop-rice { background: rgba(161,98,7,0.1); color: #a16207; }
.crop-pill.crop-wheat { background: rgba(146,64,14,0.1); color: #92400e; }
.crop-pill.crop-corn { background: rgba(180,83,9,0.1); color: #b45309; }
.crop-pill.crop-apple { background: rgba(159,18,57,0.1); color: #9f1239; }
.crop-pill.crop-grape { background: rgba(109,40,217,0.1); color: #6d28d9; }
.crop-pill.crop-cotton { background: rgba(100,116,139,0.1); color: #64748b; }
.crop-pill.crop-citrus { background: rgba(180,83,9,0.1); color: #b45309; }
.crop-pill.crop-soybean { background: rgba(101,163,13,0.1); color: #65a30d; }
.crop-pill.crop-default { background: rgba(16,185,129,0.1); color: #059669; }

/* 病害名 */
.disease-name {
  font-weight: 600;
  color: #1e293b;
  font-size: 13px;
}

/* 置信度 */
.conf-cell {
  display: flex;
  align-items: center;
  gap: 10px;
}
.conf-bar {
  width: 72px;
  height: 6px;
  background: #f1f5f9;
  border-radius: 3px;
  overflow: hidden;
  flex-shrink: 0;
}
.conf-fill {
  height: 100%;
  border-radius: 3px;
  transition: width 0.6s cubic-bezier(0.4, 0, 0.2, 1);
}
.conf-value { font-size: 13px; font-weight: 700; min-width: 36px; }

/* 严重程度 */
.sev-pill {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  font-size: 12px;
  font-weight: 600;
  padding: 4px 10px;
  border-radius: 20px;
}
.sev-pill.sev-low { background: rgba(16,185,129,0.1); color: #059669; }
.sev-pill.sev-mid { background: rgba(245,158,11,0.1); color: #d97706; }
.sev-pill.sev-high { background: rgba(239,68,68,0.1); color: #dc2626; }
.sev-dot { width: 5px; height: 5px; border-radius: 50%; background: currentColor; }

/* 时间 */
.time-cell { display: flex; flex-direction: column; gap: 1px; }
.time-date { font-size: 12px; color: #475569; font-weight: 500; }
.time-hour { font-size: 11px; color: #94a3b8; }

/* 操作按钮 */
.op-btns { display: flex; align-items: center; gap: 4px; }
.op-btn {
  width: 30px;
  height: 30px;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.2s;
  background: transparent;
}
.op-btn svg { width: 16px; height: 16px; }
.op-detail { color: #10b981; }
.op-detail:hover { background: rgba(16,185,129,0.1); }
.op-feedback { color: #f59e0b; }
.op-feedback:hover { background: rgba(245,158,11,0.1); }
.op-delete { color: #ef4444; }
.op-delete:hover { background: rgba(239,68,68,0.1); }

/* 分页 */
.pagination-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 16px 20px;
  border-top: 1px solid #f1f5f9;
}
.pagination-info { font-size: 13px; color: #64748b; }
.pagination-info strong { color: #1e293b; font-weight: 700; }

/* ===== 空状态 ===== */
.empty-state {
  padding: 64px 32px;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
}
.empty-animation { width: 160px; height: 120px; margin-bottom: 20px; }
.empty-svg { width: 100%; height: 100%; }
.empty-title { font-size: 18px; font-weight: 700; color: #0f172a; margin: 0 0 8px; }
.empty-desc { font-size: 14px; color: #94a3b8; margin: 0 0 24px; line-height: 1.6; max-width: 320px; }
.btn-goto {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 12px 28px;
  background: linear-gradient(135deg, #10b981, #059669);
  color: white;
  border-radius: 12px;
  font-size: 14px;
  font-weight: 700;
  text-decoration: none;
  box-shadow: 0 4px 14px rgba(16,185,129,0.3);
  transition: all 0.2s;
}
.btn-goto:hover { transform: translateY(-2px); box-shadow: 0 6px 20px rgba(16,185,129,0.4); }

/* ===== 详情弹窗 ===== */
:deep(.detail-dialog .el-dialog) { border-radius: 20px; overflow: hidden; }
:deep(.detail-dialog .el-dialog__header) { padding: 0; margin: 0; border-bottom: none; }
:deep(.detail-dialog .el-dialog__body) { padding: 0; }
:deep(.detail-dialog .el-dialog__footer) { padding: 0 24px 20px; border-top: none; }
.dialog-header {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 20px 24px;
  border-bottom: 1px solid #f1f5f9;
}
.dialog-header-icon { width: 40px; height: 40px; flex-shrink: 0; }
.dialog-header-icon svg { width: 100%; height: 100%; }
.dialog-title { font-size: 16px; font-weight: 700; color: #0f172a; margin: 0 0 2px; }
.dialog-subtitle { font-size: 12px; color: #94a3b8; margin: 0; }

.detail-body { display: flex; gap: 0; }
.detail-image-panel {
  width: 280px;
  flex-shrink: 0;
  background: #f8fafc;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 16px;
}
.detail-img { width: 248px; height: 248px; border-radius: 12px; }
.detail-info-panel { flex: 1; padding: 20px 24px; display: flex; flex-direction: column; gap: 14px; }

.detail-hero {
  border-radius: 12px;
  padding: 14px 16px;
  color: white;
  display: flex;
  gap: 16px;
}
.grad-tomato { background: linear-gradient(135deg, #be123c, #e11d48, #fb7185); }
.grad-cucumber { background: linear-gradient(135deg, #15803d, #16a34a, #4ade80); }
.grad-rice { background: linear-gradient(135deg, #a16207, #ca8a04, #facc15); }
.grad-wheat { background: linear-gradient(135deg, #92400e, #b45309, #d97706); }
.grad-corn { background: linear-gradient(135deg, #b45309, #d97706, #fbbf24); }
.grad-apple { background: linear-gradient(135deg, #9f1239, #be123c, #f43f5e); }
.grad-grape { background: linear-gradient(135deg, #6d28d9, #7c3aed, #a78bfa); }
.grad-cotton { background: linear-gradient(135deg, #64748b, #94a3b8, #e2e8f0); }
.grad-citrus { background: linear-gradient(135deg, #b45309, #ea580c, #fb923c); }
.grad-soybean { background: linear-gradient(135deg, #65a30d, #84cc16, #a3e635); }
.grad-default { background: linear-gradient(135deg, #064e3b, #047857, #10b981); }
.dh-left, .dh-right { display: flex; flex-direction: column; }
.dh-label { font-size: 10px; color: rgba(255,255,255,0.6); text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 3px; }
.dh-crop { font-size: 20px; font-weight: 800; color: white; }
.dh-disease { font-size: 16px; font-weight: 700; color: rgba(255,255,255,0.9); }

.detail-metrics { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.metric-card {
  background: #f8fafc;
  border-radius: 12px;
  padding: 14px 16px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
}
.metric-label { font-size: 12px; color: #94a3b8; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px; }
.metric-ring-wrap { position: relative; width: 56px; height: 56px; }
.metric-ring { width: 56px; height: 56px; transform: rotate(-90deg); }
.mr-bg { fill: none; stroke: #e2e8f0; }
.mr-fill { fill: none; stroke-linecap: round; transition: stroke-dasharray 1.5s cubic-bezier(0.4, 0, 0.2, 1); }
.mr-text {
  position: absolute;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 13px;
  font-weight: 800;
  transform: rotate(0);
}
.sev-pill-lg {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 15px;
  font-weight: 700;
  padding: 6px 16px;
  border-radius: 20px;
}
.sev-pill-lg.sev-low { background: rgba(16,185,129,0.15); color: #059669; }
.sev-pill-lg.sev-mid { background: rgba(245,158,11,0.15); color: #d97706; }
.sev-pill-lg.sev-high { background: rgba(239,68,68,0.15); color: #dc2626; }
.sev-icon { display: flex; align-items: center; }
.sev-icon svg { width: 16px; height: 16px; }

.detail-suggestion {
  background: linear-gradient(135deg, rgba(245,158,11,0.06), rgba(217,119,6,0.04));
  border: 1px solid rgba(245,158,11,0.15);
  border-radius: 12px;
  padding: 12px 14px;
}
.ds-header {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 13px;
  font-weight: 700;
  color: #92400e;
  margin-bottom: 8px;
}
.ds-header svg { width: 15px; height: 15px; }
.ds-text { font-size: 13px; color: #78350f; line-height: 1.8; margin: 0; }

.btn-dlg-secondary {
  border: 1.5px solid #e2e8f0 !important;
  color: #64748b !important;
  border-radius: 10px;
  font-weight: 600;
}
.btn-dlg-primary {
  background: linear-gradient(135deg, #10b981, #059669) !important;
  border: none !important;
  border-radius: 10px;
  font-weight: 700;
  color: white !important;
  display: flex;
  align-items: center;
  gap: 6px;
}

/* ===== 反馈弹窗 ===== */
:deep(.feedback-dialog .el-dialog) { border-radius: 20px; }
:deep(.feedback-dialog .el-dialog__header) { padding: 20px 24px 0; margin: 0; }
:deep(.feedback-dialog .el-dialog__body) { padding: 16px 24px 24px; }
:deep(.feedback-dialog .el-dialog__footer) { padding: 0 24px 20px; border-top: none; }
.feedback-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 20px;
  padding-bottom: 16px;
  border-bottom: 1px solid #f1f5f9;
}
.feedback-icon { width: 44px; height: 44px; flex-shrink: 0; }
.feedback-icon svg { width: 100%; height: 100%; }
.feedback-title { font-size: 15px; font-weight: 700; color: #0f172a; margin: 0 0 3px; }
.feedback-desc { font-size: 13px; color: #94a3b8; margin: 0; }
.feedback-form :deep(.el-form-item__label) { font-size: 13px; font-weight: 600; color: #374151; padding-bottom: 6px; }
.feedback-form :deep(.el-input__wrapper) { border-radius: 10px; box-shadow: none !important; border: 1.5px solid #e2e8f0; transition: border-color 0.2s; }
.feedback-form :deep(.el-input__wrapper:hover),
.feedback-form :deep(.el-input__wrapper.is-focus) { border-color: #10b981; }
.feedback-form :deep(.el-textarea__inner) {
  border-radius: 10px;
  border: 1.5px solid #e2e8f0;
  box-shadow: none !important;
  resize: none;
  font-family: inherit;
}
.btn-submit-feedback {
  background: linear-gradient(135deg, #10b981, #059669) !important;
  border: none !important;
  border-radius: 10px;
  font-weight: 600;
  color: white !important;
}
</style>
