<template>
  <div class="yields-page">
    <!-- Hero 区域 -->
    <div class="hero-section">
      <div class="hero-bg"></div>
      <div class="hero-content">
        <div class="hero-icon">
          <svg viewBox="0 0 48 48" fill="none">
            <circle cx="24" cy="24" r="22" fill="rgba(255,255,255,0.15)" stroke="rgba(255,255,255,0.3)" stroke-width="1.5"/>
            <rect x="10" y="28" width="28" height="14" rx="4" fill="rgba(255,255,255,0.15)" stroke="white" stroke-width="1.5"/>
            <path d="M10 32h28M18 28v-8l-4 4M30 28v-8l4 4" stroke="white" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
        </div>
        <div class="hero-text">
          <h1 class="hero-title">产量记录</h1>
          <p class="hero-sub">记录各作物的产量数据，分析产量趋势与影响因素</p>
        </div>
        <div class="hero-actions">
          <el-button class="btn-outline" @click="handleGenerate">导入示例数据</el-button>
          <el-button class="add-btn" @click="showForm = true">
            <svg viewBox="0 0 20 20" fill="currentColor" width="15" height="15">
              <path fill-rule="evenodd" d="M10 3a1 1 0 011 1v5h5a1 1 0 110 2h-5v5a1 1 0 11-2 0v-5H4a1 1 0 110-2h5V4a1 1 0 011-1z" clip-rule="evenodd"/>
            </svg>
            添加记录
          </el-button>
        </div>
      </div>
    </div>

    <!-- 主体玻璃卡片 -->
    <div class="glass-card main-card" v-loading="loading">
      <!-- 统计卡片 -->
      <div class="stats-row">
        <div v-for="(s, i) in statCards" :key="i" class="stat-tile">
          <span class="st-label">{{ s.label }}</span>
          <span class="st-val">{{ s.value }}</span>
        </div>
      </div>

      <!-- 表格 -->
      <div class="table-section">
        <div v-if="records.length > 0" class="table-wrap">
          <table class="yield-table">
            <thead>
              <tr>
                <th>作物</th>
                <th>地块</th>
                <th>面积（亩）</th>
                <th>预期产量</th>
                <th>实际产量</th>
                <th>记录日期</th>
                <th>操作</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="row in records" :key="row.id" class="yield-row">
                <td><span class="crop-tag">{{ row.crop_name }}</span></td>
                <td><span class="field-name">{{ row.field_name || '—' }}</span></td>
                <td><span class="mono">{{ row.area ?? '—' }}</span></td>
                <td><span class="mono yield-exp">{{ row.expected_yield ?? '—' }} {{ row.yield_unit }}</span></td>
                <td><span class="mono yield-actual">{{ row.actual_yield ?? '—' }} {{ row.yield_unit }}</span></td>
                <td><span class="time-text">{{ fmtDate(row.record_date) }}</span></td>
                <td>
                  <button class="btn-del" @click="handleDelete(row.id)">
                    <svg viewBox="0 0 16 16" fill="currentColor" width="13" height="13">
                      <path d="M5.5 5.5A.5.5 0 016 6v6a.5.5 0 01-1 0V6a.5.5 0 01.5-.5zm2.5 0a.5.5 0 01.5.5v6a.5.5 0 01-1 0V6a.5.5 0 01.5-.5zm3 .5a.5.5 0 00-1 0v6a.5.5 0 001 0V6z"/>
                      <path fill-rule="evenodd" d="M14.5 3a1 1 0 01-1 1H13v9a2 2 0 01-2 2H5a2 2 0 01-2-2V4h-.5a1 1 0 01-1-1V2a1 1 0 011-1H6a1 1 0 011-1h2a1 1 0 011 1h3.5a1 1 0 011 1v1zM4.118 4L4 4.059V13a1 1 0 001 1h6a1 1 0 001-1V4.059L11.882 4H4.118zM2.5 3V2h9v1h-9z"/>
                    </svg>
                    删除
                  </button>
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <div v-else class="empty-state">
          <div class="empty-animation">
            <svg viewBox="0 0 120 100" fill="none" class="empty-svg">
              <circle cx="60" cy="50" r="45" fill="rgba(16,185,129,0.05)" stroke="rgba(16,185,129,0.12)" stroke-width="1.5" stroke-dasharray="5 3"/>
              <rect x="30" y="30" width="60" height="40" rx="8" fill="rgba(16,185,129,0.06)" stroke="rgba(16,185,129,0.2)" stroke-width="1.5" stroke-dasharray="4 3"/>
              <path d="M42 48l8-10 8 8 12-14 8 10" stroke="#10b981" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
          </div>
          <h3 class="empty-title">暂无产量记录</h3>
          <p class="empty-desc">开始记录您的作物产量，追踪生产效率</p>
        </div>

        <div v-if="pagination.total > 0" class="pagination-row">
          <span class="pagination-info">共 <strong>{{ pagination.total }}</strong> 条记录</span>
          <el-pagination v-model:current-page="pagination.page" v-model:page-size="pagination.page_size" :total="pagination.total" :page-sizes="[10, 20, 50]" layout="sizes, prev, pager, next" @size-change="handleSizeChange" @current-change="handlePageChange" />
        </div>
      </div>
    </div>

    <!-- 添加弹窗 -->
    <el-dialog v-model="showForm" title="" width="500px" class="add-dialog">
      <template #header>
        <div class="dialog-header">
          <div class="dialog-header-icon">
            <svg viewBox="0 0 24 24" fill="none">
              <circle cx="12" cy="12" r="10" fill="rgba(16,185,129,0.1)" stroke="#10b981" stroke-width="1.5"/>
              <path d="M12 7v5m0 3h.01" stroke="#10b981" stroke-width="2" stroke-linecap="round"/>
            </svg>
          </div>
          <div>
            <p class="dialog-title">添加产量记录</p>
            <p class="dialog-subtitle">记录作物产量数据</p>
          </div>
        </div>
      </template>
      <el-form :model="form" label-position="top" class="add-form">
        <div class="form-row">
          <el-form-item label="作物名称" required><el-input v-model="form.crop_name" placeholder="如：番茄、水稻" /></el-form-item>
          <el-form-item label="地块名称"><el-input v-model="form.field_name" placeholder="如：一号温室" /></el-form-item>
        </div>
        <el-form-item label="面积（亩）"><el-input-number v-model="form.area" :min="0" :precision="2" style="width:100%" /></el-form-item>
        <div class="form-row">
          <el-form-item label="预期产量（kg）"><el-input-number v-model="form.expected_yield" :min="0" style="width:100%" /></el-form-item>
          <el-form-item label="实际产量（kg）"><el-input-number v-model="form.actual_yield" :min="0" style="width:100%" /></el-form-item>
        </div>
        <el-form-item label="产量单位"><el-select v-model="form.yield_unit" style="width:100%"><el-option label="kg（千克）" value="kg" /><el-option label="吨" value="吨" /></el-select></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="showForm = false">取消</el-button>
        <el-button type="primary" class="btn-submit" @click="handleCreate">确定添加</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, computed, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { yieldApi, type YieldRecord } from '@/api/yield'

const loading = ref(false)
const records = ref<YieldRecord[]>([])
const showForm = ref(false)
const form = reactive({ crop_name: '', field_name: '', area: undefined as number | undefined, expected_yield: undefined as number | undefined, actual_yield: undefined as number | undefined, yield_unit: 'kg' })
const pagination = reactive({ page: 1, page_size: 20, total: 0 })

const statCards = computed(() => {
  const crops = [...new Set(records.value.map(r => r.crop_name))]
  const total = records.value.length
  const areas = records.value.reduce((s, r) => s + (r.area || 0), 0)
  const yields = records.value.reduce((s, r) => s + (r.actual_yield || 0), 0)
  return [
    { label: '作物种类', value: crops.length || '—' },
    { label: '记录总数', value: total || '—' },
    { label: '总面积（亩）', value: areas > 0 ? areas.toFixed(1) : '—' },
    { label: '总产量（kg）', value: yields > 0 ? yields.toFixed(0) : '—' },
  ]
})

async function fetchList() {
  loading.value = true
  try {
    const res = await yieldApi.getList({ page: pagination.page, page_size: pagination.page_size })
    records.value = res.items
    pagination.total = res.total
  } catch { ElMessage.error('获取列表失败') }
  finally { loading.value = false }
}

async function handleCreate() {
  if (!form.crop_name) { ElMessage.warning('请输入作物名称'); return }
  try {
    await yieldApi.create(form as any)
    ElMessage.success('添加成功')
    showForm.value = false
    Object.assign(form, { crop_name: '', field_name: '', area: undefined, expected_yield: undefined, actual_yield: undefined, yield_unit: 'kg' })
    fetchList()
  } catch { ElMessage.error('添加失败') }
}

async function handleDelete(id: number) {
  try { await yieldApi.delete(id); ElMessage.success('删除成功'); fetchList() } catch { ElMessage.error('删除失败') }
}

async function handleGenerate() {
  try { const res = await yieldApi.generate(); ElMessage.success(res.message); pagination.page = 1; fetchList() } catch { ElMessage.error('生成失败') }
}

function handleSizeChange() {
  pagination.page = 1
  fetchList()
}

function handlePageChange() {
  fetchList()
}

function fmtDate(d: string | null) { if (!d) return '—'; return new Date(d).toLocaleDateString('zh-CN') }

onMounted(() => { fetchList() })
</script>

<style scoped>
.yields-page { display: flex; flex-direction: column; gap: 20px; padding-bottom: 32px; }

/* ===== Hero ===== */
.hero-section { position: relative; border-radius: 20px; overflow: hidden; background: linear-gradient(135deg, #064e3b 0%, #047857 50%, #059669 100%); }
.hero-bg { position: absolute; inset: 0; background: radial-gradient(ellipse at 80% 20%, rgba(255,255,255,0.08) 0%, transparent 60%), radial-gradient(ellipse at 20% 80%, rgba(16,185,129,0.3) 0%, transparent 50%); }
.hero-content { position: relative; z-index: 1; padding: 20px 24px; display: flex; align-items: center; gap: 16px; }
.hero-icon { flex-shrink: 0; width: 48px; height: 48px; }
.hero-icon svg { width: 100%; height: 100%; }
.hero-text { flex: 1; }
.hero-title { font-size: 20px; font-weight: 800; color: white; margin: 0 0 3px; }
.hero-sub { font-size: 13px; color: rgba(255,255,255,0.65); margin: 0; }
.hero-actions { display: flex; gap: 10px; }
.hero-actions .add-btn, .hero-actions .btn-outline {
  height: 38px; border-radius: 10px; font-weight: 600; font-size: 13px;
  display: flex; align-items: center; gap: 6px;
}
.hero-actions .add-btn {
  background: rgba(255,255,255,0.15) !important;
  border: 1px solid rgba(255,255,255,0.25) !important;
  color: white !important; backdrop-filter: blur(4px); transition: all 0.2s;
}
.hero-actions .add-btn:hover { background: rgba(255,255,255,0.25) !important; }
.hero-actions .btn-outline {
  background: transparent !important;
  border: 1px solid rgba(255,255,255,0.25) !important;
  color: rgba(255,255,255,0.8) !important; transition: all 0.2s;
}
.hero-actions .btn-outline:hover { background: rgba(255,255,255,0.1) !important; }

.add-btn {
  height: 38px; border-radius: 10px;
  background: rgba(255,255,255,0.15) !important;
  border: 1px solid rgba(255,255,255,0.25) !important;
  color: white !important; font-weight: 600; font-size: 13px;
  display: flex; align-items: center; gap: 6px;
  backdrop-filter: blur(4px); transition: all 0.2s;
}
.add-btn:hover { background: rgba(255,255,255,0.25) !important; transform: translateY(-1px); }

/* ===== 玻璃卡片 ===== */
.glass-card { background: white; border-radius: 20px; border: 1px solid rgba(241,245,249,0.8); box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 16px rgba(0,0,0,0.04); overflow: hidden; }
.main-card { padding: 0; position: relative; }

/* ===== 统计卡片 ===== */
.stats-row { display: grid; grid-template-columns: repeat(4, 1fr); border-bottom: 1px solid #f1f5f9; }
.stat-tile { display: flex; flex-direction: column; gap: 4px; padding: 16px 20px; border-right: 1px solid #f1f5f9; transition: background 0.2s; }
.stat-tile:last-child { border-right: none; }
.stat-tile:hover { background: #fafbfc; }
.st-label { font-size: 12px; color: #94a3b8; }
.st-val { font-size: 22px; font-weight: 800; color: #0f172a; }

/* ===== 表格 ===== */
.table-section { padding: 0; }
.table-wrap { overflow-x: auto; }
.yield-table { width: 100%; border-collapse: collapse; font-size: 14px; }
.yield-table thead tr { background: #f8fafc; }
.yield-table th {
  padding: 12px 16px; text-align: left;
  font-size: 12px; font-weight: 700; color: #64748b;
  text-transform: uppercase; letter-spacing: 0.5px;
  border-bottom: 1px solid #f1f5f9; white-space: nowrap;
}
.yield-row { border-bottom: 1px solid #f8fafc; transition: background 0.15s; }
.yield-row:hover { background: #fafbfc; }
.yield-row:last-child { border-bottom: none; }
.yield-table td { padding: 14px 16px; vertical-align: middle; }
.crop-tag { font-size: 12px; font-weight: 700; background: rgba(16,185,129,0.1); color: #059669; padding: 4px 12px; border-radius: 20px; }
.field-name { font-size: 13px; color: #475569; }
.mono { font-size: 13px; color: #1e293b; font-weight: 600; font-family: 'JetBrains Mono', monospace; }
.yield-exp { color: #94a3b8; }
.yield-actual { color: #059669; }
.time-text { font-size: 12px; color: #94a3b8; }
.btn-del {
  display: flex; align-items: center; gap: 5px;
  font-size: 12px; font-weight: 600; padding: 5px 12px;
  border-radius: 8px; border: 1px solid rgba(239,68,68,0.3);
  color: #ef4444; background: transparent; cursor: pointer; transition: all 0.2s;
}
.btn-del:hover { background: rgba(239,68,68,0.08); }

/* ===== 空状态 ===== */
.empty-state { display: flex; flex-direction: column; align-items: center; text-align: center; padding: 60px 32px; }
.empty-animation { width: 120px; height: 100px; margin-bottom: 20px; }
.empty-svg { width: 100%; height: 100%; }
.empty-title { font-size: 18px; font-weight: 700; color: #0f172a; margin: 0 0 8px; }
.empty-desc { font-size: 14px; color: #94a3b8; margin: 0; }

/* ===== 分页 ===== */
.pagination-row { display: flex; align-items: center; justify-content: space-between; padding: 16px 20px; border-top: 1px solid #f1f5f9; }
.pagination-info { font-size: 13px; color: #64748b; }
.pagination-info strong { color: #1e293b; font-weight: 700; }

/* ===== 弹窗 ===== */
:deep(.add-dialog .el-dialog) { border-radius: 20px; overflow: hidden; }
:deep(.add-dialog .el-dialog__header) { padding: 0; margin: 0; border-bottom: none; }
:deep(.add-dialog .el-dialog__body) { padding: 0; }
:deep(.add-dialog .el-dialog__footer) { padding: 0 24px 20px; border-top: none; }
.dialog-header { display: flex; align-items: center; gap: 12px; padding: 20px 24px; border-bottom: 1px solid #f1f5f9; }
.dialog-header-icon { width: 40px; height: 40px; flex-shrink: 0; }
.dialog-header-icon svg { width: 100%; height: 100%; }
.dialog-title { font-size: 16px; font-weight: 700; color: #0f172a; margin: 0 0 2px; }
.dialog-subtitle { font-size: 12px; color: #94a3b8; margin: 0; }
.add-form { padding: 20px 24px 0; }
.form-row { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
.btn-submit { background: linear-gradient(135deg, #10b981, #059669) !important; border: none !important; border-radius: 10px; font-weight: 600; color: white !important; }
</style>
