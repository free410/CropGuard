<template>
  <div class="users-page">
    <!-- Hero 区域 -->
    <div class="hero-section">
      <div class="hero-bg"></div>
      <div class="hero-content">
        <div class="hero-icon">
          <svg viewBox="0 0 48 48" fill="none">
            <circle cx="24" cy="24" r="22" fill="rgba(255,255,255,0.15)" stroke="rgba(255,255,255,0.3)" stroke-width="1.5"/>
            <circle cx="18" cy="20" r="6" fill="rgba(255,255,255,0.2)" stroke="white" stroke-width="1.5"/>
            <path d="M6 40c0-6.627 5.373-12 12-12s12 5.373 12 12" stroke="white" stroke-width="1.5" stroke-linecap="round"/>
            <circle cx="34" cy="20" r="4" fill="rgba(255,255,255,0.2)" stroke="white" stroke-width="1.5"/>
            <path d="M26 40c0-4.418 3.582-8 8-8s8 3.582 8 8" stroke="white" stroke-width="1.5" stroke-linecap="round"/>
          </svg>
        </div>
        <div class="hero-text">
          <h1 class="hero-title">用户管理</h1>
          <p class="hero-sub">管理系统用户账号与权限</p>
        </div>
      </div>
    </div>

    <!-- 主体玻璃卡片 -->
    <div class="glass-card main-card" v-loading="loading">
      <!-- 搜索栏 -->
      <div class="filter-section">
        <div class="search-input-wrap">
          <svg class="search-icon" viewBox="0 0 20 20" fill="currentColor">
            <path fill-rule="evenodd" d="M8 4a4 4 0 100 8 4 4 0 000-8zM2 8a6 6 0 1110.89 3.476l4.817 4.817a1 1 0 01-1.414 1.414l-4.816-4.816A6 6 0 012 8z" clip-rule="evenodd"/>
          </svg>
          <input v-model="searchForm.keyword" class="search-input" placeholder="搜索用户名..." @keyup.enter="fetchUsers" />
        </div>
        <el-button class="btn-search" @click="fetchUsers">搜索</el-button>
        <el-button class="btn-reset" @click="resetSearch">重置</el-button>
        <span class="filter-count">{{ pagination.total }} 位用户</span>
      </div>

      <!-- 表格 -->
      <div class="table-section">
        <div v-if="users.length > 0" class="table-wrap">
          <table class="user-table">
            <thead>
              <tr>
                <th class="col-id">ID</th>
                <th class="col-user">用户</th>
                <th class="col-phone">手机号</th>
                <th class="col-role">角色</th>
                <th class="col-status">状态</th>
                <th class="col-time">注册时间</th>
                <th class="col-op">操作</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="row in users" :key="row.id" class="user-row">
                <td class="col-id"><span class="id-tag">{{ row.id }}</span></td>
                <td class="col-user">
                  <div class="user-cell">
                    <div class="user-av"><span>{{ row.username?.charAt(0).toUpperCase() }}</span></div>
                    <span class="user-n">{{ row.username }}</span>
                  </div>
                </td>
                <td class="col-phone"><span class="phone-v">{{ row.phone || '—' }}</span></td>
                <td class="col-role">
                  <span class="role-tag" :class="row.role === 'admin' ? 'role-admin' : 'role-user'">
                    {{ row.role === 'admin' ? '管理员' : '普通用户' }}
                  </span>
                </td>
                <td class="col-status">
                  <span class="status-badge" :class="`status-${row.status}`">{{ getStatusText(row.status) }}</span>
                </td>
                <td class="col-time"><span class="time-v">{{ fmtDate(row.create_time) }}</span></td>
                <td class="col-op" @click.stop>
                  <div class="op-btns">
                    <el-dropdown trigger="click" placement="bottom-start">
                      <button class="op-btn-status">
                        修改状态 <svg viewBox="0 0 10 10" fill="currentColor" width="8" height="8"><path d="M2 3l3 3 3-3H2z"/></svg>
                      </button>
                      <template #dropdown>
                        <el-dropdown-menu>
                          <el-dropdown-item @click="changeStatus(row.id, 'active')">
                            <svg viewBox="0 0 16 16" fill="currentColor" width="14" height="14"><circle cx="8" cy="8" r="6" fill="#10b981" opacity=".2"/><path d="M5.5 8l2 2 3-3" stroke="#10b981" stroke-width="1.5" fill="none" stroke-linecap="round"/></svg>
                            启用
                          </el-dropdown-item>
                          <el-dropdown-item @click="changeStatus(row.id, 'inactive')">
                            <svg viewBox="0 0 16 16" fill="currentColor" width="14" height="14"><circle cx="8" cy="8" r="6" fill="#9ca3af" opacity=".2"/><path d="M6 8h4" stroke="#9ca3af" stroke-width="1.5" stroke-linecap="round"/></svg>
                            禁用
                          </el-dropdown-item>
                          <el-dropdown-item @click="changeStatus(row.id, 'banned')">
                            <svg viewBox="0 0 16 16" fill="currentColor" width="14" height="14"><circle cx="8" cy="8" r="6" fill="#ef4444" opacity=".2"/><path d="M5 5l6 6M11 5l-6 6" stroke="#ef4444" stroke-width="1.5" stroke-linecap="round"/></svg>
                            封禁
                          </el-dropdown-item>
                        </el-dropdown-menu>
                      </template>
                    </el-dropdown>
                    <button class="op-btn-del" @click="handleDelete(row.id)">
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
              <circle cx="60" cy="50" r="45" fill="rgba(16,185,129,0.05)" stroke="rgba(16,185,129,0.12)" stroke-width="1.5" stroke-dasharray="5 3"/>
              <circle cx="60" cy="38" r="14" fill="rgba(16,185,129,0.06)" stroke="rgba(16,185,129,0.2)" stroke-width="1.5" stroke-dasharray="4 3"/>
              <path d="M36 72c0-13.255 10.745-24 24-24s24 10.745 24 24" stroke="rgba(16,185,129,0.2)" stroke-width="1.5" stroke-linecap="round" stroke-dasharray="4 3"/>
            </svg>
          </div>
          <h3 class="empty-title">暂无用户数据</h3>
          <p class="empty-desc">系统中暂无注册用户</p>
        </div>

        <div v-if="pagination.total > 0" class="pagination-row">
          <span class="pagination-info">共 <strong>{{ pagination.total }}</strong> 位用户</span>
          <el-pagination
            v-model:current-page="pagination.page"
            v-model:page-size="pagination.page_size"
            :total="pagination.total"
            :page-sizes="[10, 20, 50]"
            layout="sizes, prev, pager, next"
            @size-change="fetchUsers"
            @current-change="fetchUsers"
          />
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { userApi, type UserInfo } from '@/api/user'

const loading = ref(false)
const users = ref<UserInfo[]>([])
const searchForm = reactive({ keyword: '' })
const pagination = reactive({ page: 1, page_size: 10, total: 0 })

async function fetchUsers() {
  loading.value = true
  try {
    const res = await userApi.getList({
      page: pagination.page,
      page_size: pagination.page_size,
      keyword: searchForm.keyword || undefined
    })
    users.value = res.items
    pagination.total = res.total
  } catch { ElMessage.error('获取用户列表失败') }
  finally { loading.value = false }
}

function resetSearch() { searchForm.keyword = ''; pagination.page = 1; fetchUsers() }

async function changeStatus(id: number, status: string) {
  try {
    await userApi.updateStatus(id, { status })
    ElMessage.success('状态修改成功')
    fetchUsers()
  } catch { ElMessage.error('状态修改失败') }
}

async function handleDelete(id: number) {
  try {
    await ElMessageBox.confirm('确定删除这个用户吗？此操作不可恢复！', '警告', { type: 'warning' })
    await userApi.delete(id)
    ElMessage.success('删除成功')
    fetchUsers()
  } catch {}
}

function getStatusText(s: string) {
  if (s === 'active') return '正常'
  if (s === 'banned') return '已封禁'
  return '已禁用'
}

function fmtDate(d: string) { return new Date(d).toLocaleString('zh-CN') }

onMounted(() => { fetchUsers() })
</script>

<style scoped>
.users-page { display: flex; flex-direction: column; gap: 20px; padding-bottom: 32px; }

/* ===== Hero ===== */
.hero-section { position: relative; border-radius: 20px; overflow: hidden; background: linear-gradient(135deg, #064e3b 0%, #047857 50%, #059669 100%); }
.hero-bg { position: absolute; inset: 0; background: radial-gradient(ellipse at 80% 20%, rgba(255,255,255,0.08) 0%, transparent 60%), radial-gradient(ellipse at 20% 80%, rgba(16,185,129,0.3) 0%, transparent 50%); }
.hero-content { position: relative; z-index: 1; padding: 20px 24px; display: flex; align-items: center; gap: 16px; }
.hero-icon { flex-shrink: 0; width: 48px; height: 48px; }
.hero-icon svg { width: 100%; height: 100%; }
.hero-text { flex: 1; }
.hero-title { font-size: 20px; font-weight: 800; color: white; margin: 0 0 3px; }
.hero-sub { font-size: 13px; color: rgba(255,255,255,0.65); margin: 0; }

/* ===== 玻璃卡片 ===== */
.glass-card { background: white; border-radius: 20px; border: 1px solid rgba(241,245,249,0.8); box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 16px rgba(0,0,0,0.04); overflow: hidden; }
.main-card { padding: 0; position: relative; }

/* ===== 筛选栏 ===== */
.filter-section {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 14px 20px;
  border-bottom: 1px solid #f1f5f9;
  background: #fafbfc;
}
.search-input-wrap { position: relative; display: flex; align-items: center; flex: 1; max-width: 280px; }
.search-icon { position: absolute; left: 12px; width: 15px; height: 15px; color: #94a3b8; pointer-events: none; z-index: 1; }
.search-input {
  width: 100%;
  height: 38px;
  padding: 0 12px 0 36px;
  border: 1.5px solid #e2e8f0;
  border-radius: 10px;
  font-size: 13px;
  color: #1e293b;
  background: white;
  outline: none;
  transition: all 0.2s;
}
.search-input:focus { border-color: #10b981; box-shadow: 0 0 0 3px rgba(16,185,129,0.1); }
.search-input::placeholder { color: #94a3b8; }
.btn-search, .btn-reset { height: 38px; border-radius: 10px; font-size: 13px; font-weight: 600; padding: 0 16px; }
.btn-search { background: linear-gradient(135deg, #10b981, #059669) !important; border: none !important; color: white !important; box-shadow: 0 2px 8px rgba(16,185,129,0.25); }
.btn-reset { border: 1.5px solid #e2e8f0 !important; color: #64748b !important; background: transparent !important; }
.btn-reset:hover { border-color: #10b981 !important; color: #10b981 !important; }
.filter-count { font-size: 12px; color: #94a3b8; margin-left: auto; }

/* ===== 表格 ===== */
.table-section { padding: 0; }
.table-wrap { overflow-x: auto; }
.user-table { width: 100%; border-collapse: collapse; font-size: 14px; }
.user-table thead tr { background: #f8fafc; }
.user-table th {
  padding: 12px 16px; text-align: left;
  font-size: 12px; font-weight: 700; color: #64748b;
  text-transform: uppercase; letter-spacing: 0.5px;
  border-bottom: 1px solid #f1f5f9; white-space: nowrap;
}
.user-row { border-bottom: 1px solid #f8fafc; transition: background 0.15s; }
.user-row:hover { background: #fafbfc; }
.user-row:last-child { border-bottom: none; }
.user-table td { padding: 14px 16px; vertical-align: middle; }

.col-id { width: 60px; }
.col-user { width: 160px; }
.col-phone { width: 130px; }
.col-role { width: 100px; }
.col-status { width: 90px; }
.col-time { width: 160px; }
.col-op { width: 200px; }

.id-tag { font-size: 11px; font-weight: 700; color: #94a3b8; }
.user-cell { display: flex; align-items: center; gap: 10px; }
.user-av {
  width: 36px; height: 36px;
  background: linear-gradient(135deg, #10b981, #059669);
  border-radius: 10px;
  display: flex; align-items: center; justify-content: center;
  flex-shrink: 0;
}
.user-av span { font-size: 13px; font-weight: 700; color: white; }
.user-n { font-size: 14px; font-weight: 500; color: #1e293b; }
.phone-v { font-size: 13px; color: #94a3b8; }

.role-tag { font-size: 12px; font-weight: 600; padding: 4px 12px; border-radius: 20px; }
.role-tag.role-admin { background: rgba(239,68,68,0.1); color: #ef4444; }
.role-tag.role-user { background: rgba(16,185,129,0.1); color: #10b981; }

.status-badge { font-size: 12px; font-weight: 600; padding: 4px 12px; border-radius: 20px; }
.status-badge.status-active { background: rgba(16,185,129,0.1); color: #10b981; }
.status-badge.status-inactive { background: rgba(156,163,175,0.15); color: #9ca3af; }
.status-badge.status-banned { background: rgba(239,68,68,0.1); color: #ef4444; }

.time-v { font-size: 12px; color: #94a3b8; }

.op-btns { display: flex; align-items: center; gap: 6px; }
.op-btn-status {
  display: flex; align-items: center; gap: 5px;
  font-size: 12px; font-weight: 600; padding: 5px 12px;
  border-radius: 8px; border: 1px solid #e2e8f0;
  background: transparent; color: #64748b;
  cursor: pointer; transition: all 0.2s;
}
.op-btn-status:hover { border-color: #10b981; color: #10b981; background: rgba(16,185,129,0.05); }
.op-btn-del {
  display: flex; align-items: center; gap: 5px;
  font-size: 12px; font-weight: 600; padding: 5px 12px;
  border-radius: 8px; border: 1px solid rgba(239,68,68,0.25);
  background: transparent; color: #ef4444;
  cursor: pointer; transition: all 0.2s;
}
.op-btn-del:hover { background: rgba(239,68,68,0.08); }

/* ===== 空状态 ===== */
.empty-state { display: flex; flex-direction: column; align-items: center; text-align: center; padding: 80px 32px; }
.empty-animation { width: 120px; height: 100px; margin-bottom: 20px; }
.empty-svg { width: 100%; height: 100%; }
.empty-title { font-size: 18px; font-weight: 700; color: #0f172a; margin: 0 0 8px; }
.empty-desc { font-size: 14px; color: #94a3b8; margin: 0; }

/* ===== 分页 ===== */
.pagination-row { display: flex; align-items: center; justify-content: space-between; padding: 16px 20px; border-top: 1px solid #f1f5f9; }
.pagination-info { font-size: 13px; color: #64748b; }
.pagination-info strong { color: #1e293b; font-weight: 700; }
</style>
