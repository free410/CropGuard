<template>
  <div class="center-page">
    <!-- 顶部用户信息卡 -->
    <div class="profile-header">
      <div class="profile-header-bg"></div>
      <div class="profile-header-content">
        <div class="profile-avatar">
          <span>{{ userStore.userInfo?.username?.charAt(0).toUpperCase() }}</span>
          <div class="avatar-glow"></div>
        </div>
        <div class="profile-main">
          <div class="profile-name-row">
            <h1 class="profile-name">{{ userStore.userInfo?.username }}</h1>
            <span class="profile-badge" :class="userStore.userInfo?.role === 'admin' ? 'badge-admin' : 'badge-user'">
              <svg viewBox="0 0 12 12" fill="currentColor" width="10" height="10">
                <path v-if="userStore.userInfo?.role === 'admin'" d="M6 0l1.5 3.5H11L8 6.5l1 3.5-3-2-3 2 1-3.5L1 3.5h3.5L6 0z"/>
                <path v-else d="M6 1a2 2 0 100 4 2 2 0 000-4zm0 6c2.67 0 8 1.34 8 4v2H2v-2c0-2.66 5.33-4 8-4z"/>
              </svg>
              {{ userStore.userInfo?.role === 'admin' ? '管理员' : '普通用户' }}
            </span>
          </div>
          <p class="profile-desc">管理您的个人信息与账户安全</p>
          <div class="profile-meta">
            <div class="meta-item">
              <svg viewBox="0 0 20 20" fill="currentColor" width="14">
                <path d="M2 3a1 1 0 011-1h2.153a1 1 0 01.986.836l.74 4.364a1 1 0 01-.036 1.08l-.828.828a11 11 0 007.798 7.798l.828-.828a1 1 0 011.08.036l4.364.74a1 1 0 01.836.986V17a1 1 0 01-1 1h-1C9.716 18 3 11.284 3 3V2a1 1 0 011-1z"/>
              </svg>
              <span>{{ userStore.userInfo?.phone || '未设置手机号' }}</span>
            </div>
            <div class="meta-divider"></div>
            <div class="meta-item">
              <svg viewBox="0 0 20 20" fill="currentColor" width="14">
                <path fill-rule="evenodd" d="M6 2a1 1 0 00-1 1v1H4a2 2 0 00-2 2v10a2 2 0 002 2h12a2 2 0 002-2V6a2 2 0 00-2-2h-1V3a1 1 0 10-2 0v1H7V3a1 1 0 00-1-1zm0 5a1 1 0 000 2h8a1 1 0 100-2H6z" clip-rule="evenodd"/>
              </svg>
              <span>注册于 {{ fmtDate(userStore.userInfo?.create_time) }}</span>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 设置内容 -->
    <div class="settings-section">
      <!-- 基本信息 & 修改密码 并排 -->
      <div class="settings-row">
        <!-- 基本信息 -->
        <div class="glass-card setting-card">
          <div class="sc-head">
            <div class="sc-icon">
              <svg viewBox="0 0 20 20" fill="currentColor" width="20">
                <path fill-rule="evenodd" d="M10 9a3 3 0 100-6 3 3 0 000 6zm-7 9a7 7 0 1114 0H3z" clip-rule="evenodd"/>
              </svg>
            </div>
            <div>
              <h3>基本信息</h3>
              <p>修改您的个人信息</p>
            </div>
          </div>
          <el-form ref="infoFormRef" :model="infoForm" label-position="top">
            <el-form-item label="用户名">
              <el-input v-model="infoForm.username" disabled class="custom-input" />
            </el-form-item>
            <el-form-item label="手机号">
              <el-input v-model="infoForm.phone" placeholder="请输入手机号" class="custom-input" />
            </el-form-item>
            <el-form-item class="form-action">
              <el-button class="btn-primary" @click="updateInfo">保存修改</el-button>
            </el-form-item>
          </el-form>
        </div>

        <!-- 修改密码 -->
        <div class="glass-card setting-card">
          <div class="sc-head">
            <div class="sc-icon warn">
              <svg viewBox="0 0 20 20" fill="currentColor" width="20">
                <path fill-rule="evenodd" d="M5 9V7a5 5 0 0110 0v2a2 2 0 012 2v5a2 2 0 01-2 2H5a2 2 0 01-2-2v-5a2 2 0 012-2zm8-2v2H7V7a3 3 0 016 0z" clip-rule="evenodd"/>
              </svg>
            </div>
            <div>
              <h3>修改密码</h3>
              <p>更新您的账户密码</p>
            </div>
          </div>
          <el-form ref="passwordFormRef" :model="passwordForm" :rules="passwordRules" label-position="top">
            <el-form-item label="原密码" prop="oldPassword">
              <el-input v-model="passwordForm.oldPassword" type="password" show-password placeholder="请输入原密码" class="custom-input" />
            </el-form-item>
            <el-form-item label="新密码" prop="newPassword">
              <el-input v-model="passwordForm.newPassword" type="password" show-password placeholder="请输入新密码（至少6位）" class="custom-input" />
            </el-form-item>
            <el-form-item label="确认密码" prop="confirmPassword">
              <el-input v-model="passwordForm.confirmPassword" type="password" show-password placeholder="请再次输入新密码" class="custom-input" />
            </el-form-item>
            <el-form-item class="form-action">
              <el-button class="btn-primary warn" @click="changePassword">修改密码</el-button>
            </el-form-item>
          </el-form>
        </div>
      </div>

      <!-- 安全操作 -->
      <div class="glass-card action-card">
        <div class="action-card-inner">
          <div class="action-info">
            <div class="action-icon">
              <svg viewBox="0 0 20 20" fill="currentColor" width="20">
                <path fill-rule="evenodd" d="M3 3a1 1 0 000 2v8a2 2 0 002 2h2.586l-1.293 1.293a1 1 0 101.414 1.414L10 15.414l2.293 2.293a1 1 0 001.414-1.414L12.414 15H15a2 2 0 002-2V5a1 1 0 100-2H3zm11.707 4.707a1 1 0 00-1.414-1.414L10 9.586 8.707 8.293a1 1 0 00-1.414 0l-2 2a1 1 0 101.414 1.414L8 10.414l1.293 1.293a1 1 0 001.414 0l4-4z" clip-rule="evenodd"/>
              </svg>
            </div>
            <div>
              <h3>退出登录</h3>
              <p>当前设备将退出登录状态，返回登录页面</p>
            </div>
          </div>
          <el-button class="btn-danger" @click="handleLogout">
            <svg viewBox="0 0 16 16" fill="currentColor" width="14" height="14">
              <path fill-rule="evenodd" d="M10 2a1 1 0 00-1 1v4H4a1 1 0 000 2h5v4a1 1 0 102 0V4a1 1 0 00-1-1zM2 9a1 1 0 011-1h8a1 1 0 011 1v4a1 1 0 11-2 0v-1H5v1a1 1 0 11-2 0v-4z" clip-rule="evenodd"/>
            </svg>
            退出登录
          </el-button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import { ElMessage, FormInstance, FormRules } from 'element-plus'
import { useUserStore } from '@/stores/user'
import { userApi } from '@/api/user'

const userStore = useUserStore()
const infoFormRef = ref<FormInstance>()
const passwordFormRef = ref<FormInstance>()

const infoForm = reactive({ username: '', phone: '' })
const passwordForm = reactive({ oldPassword: '', newPassword: '', confirmPassword: '' })

const validateConfirm = (rule: any, value: string, callback: any) => {
  if (value !== passwordForm.newPassword) { callback(new Error('两次输入的密码不一致')) } else { callback() }
}

const passwordRules: FormRules = {
  oldPassword: [{ required: true, message: '请输入原密码', trigger: 'blur' }],
  newPassword: [
    { required: true, message: '请输入新密码', trigger: 'blur' },
    { min: 6, message: '密码至少6位', trigger: 'blur' }
  ],
  confirmPassword: [
    { required: true, message: '请再次输入密码', trigger: 'blur' },
    { validator: validateConfirm, trigger: 'blur' }
  ]
}

onMounted(() => {
  if (userStore.userInfo) {
    infoForm.username = userStore.userInfo.username
    infoForm.phone = userStore.userInfo.phone || ''
  }
})

async function updateInfo() {
  try {
    await userApi.updateInfo({ phone: infoForm.phone })
    await userStore.fetchUserInfo()
    ElMessage.success('修改成功')
  } catch { ElMessage.error('修改失败') }
}

async function changePassword() {
  if (!passwordFormRef.value) return
  await passwordFormRef.value.validate(async (valid) => {
    if (!valid) return
    try {
      await userApi.changePassword(passwordForm.oldPassword, passwordForm.newPassword)
      ElMessage.success('密码修改成功')
      passwordFormRef.value?.resetFields()
    } catch { ElMessage.error('密码修改失败') }
  })
}

function handleLogout() { userStore.logout() }

function fmtDate(dateStr?: string) {
  if (!dateStr) return '-'
  return new Date(dateStr).toLocaleDateString('zh-CN')
}
</script>

<style scoped>
.center-page { display: flex; flex-direction: column; gap: 24px; padding-bottom: 32px; }

/* ===== 顶部用户信息卡 ===== */
.profile-header {
  position: relative;
  border-radius: 20px;
  overflow: hidden;
  background: linear-gradient(135deg, #064e3b 0%, #047857 50%, #059669 100%);
  box-shadow: 0 4px 20px rgba(16,185,129,0.25);
}
.profile-header-bg {
  position: absolute; inset: 0;
  background:
    radial-gradient(ellipse at 70% 10%, rgba(255,255,255,0.12) 0%, transparent 50%),
    radial-gradient(ellipse at 10% 90%, rgba(16,185,129,0.4) 0%, transparent 50%);
}
.profile-header-content {
  position: relative; z-index: 1;
  padding: 32px;
  display: flex;
  align-items: center;
  gap: 24px;
}
.profile-avatar {
  position: relative;
  width: 80px; height: 80px;
  background: rgba(255,255,255,0.15);
  border-radius: 22px;
  display: flex; align-items: center; justify-content: center;
  backdrop-filter: blur(12px);
  border: 2px solid rgba(255,255,255,0.25);
  flex-shrink: 0;
  box-shadow: 0 8px 24px rgba(0,0,0,0.15);
}
.profile-avatar span { font-size: 30px; font-weight: 800; color: white; }
.avatar-glow {
  position: absolute; inset: -4px;
  border-radius: 26px;
  background: linear-gradient(135deg, rgba(255,255,255,0.2), transparent);
  z-index: -1;
}
.profile-main { flex: 1; }
.profile-name-row { display: flex; align-items: center; gap: 12px; margin-bottom: 6px; }
.profile-name { font-size: 24px; font-weight: 800; color: white; margin: 0; }
.profile-badge {
  display: inline-flex; align-items: center; gap: 5px;
  font-size: 12px; font-weight: 600; padding: 4px 12px; border-radius: 20px;
}
.badge-admin { background: rgba(239,68,68,0.35); color: #fca5a5; }
.badge-user { background: rgba(52,211,153,0.3); color: #a7f3d0; }
.profile-desc { font-size: 13px; color: rgba(255,255,255,0.6); margin: 0 0 12px; }
.profile-meta { display: flex; align-items: center; gap: 12px; }
.meta-item {
  display: flex; align-items: center; gap: 6px;
  font-size: 12px; color: rgba(255,255,255,0.7);
}
.meta-item svg { opacity: 0.7; }
.meta-divider { width: 1px; height: 14px; background: rgba(255,255,255,0.2); }

/* ===== 设置区 ===== */
.settings-section { display: flex; flex-direction: column; gap: 16px; }
.settings-row { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }

/* ===== 卡片通用 ===== */
.glass-card {
  background: white;
  border-radius: 20px;
  border: 1px solid rgba(241,245,249,0.8);
  box-shadow: 0 1px 3px rgba(0,0,0,0.04), 0 4px 16px rgba(0,0,0,0.04);
  overflow: hidden;
}
.setting-card { padding: 24px; }
.sc-head { display: flex; align-items: center; gap: 14px; margin-bottom: 20px; padding-bottom: 16px; border-bottom: 1px solid #f1f5f9; }
.sc-icon {
  width: 44px; height: 44px;
  border-radius: 12px;
  background: rgba(16,185,129,0.1);
  color: #10b981;
  display: flex; align-items: center; justify-content: center;
  flex-shrink: 0;
}
.sc-icon.warn { background: rgba(245,158,11,0.1); color: #f59e0b; }
.sc-head h3 { font-size: 15px; font-weight: 700; color: #0f172a; margin: 0 0 2px; }
.sc-head p { font-size: 12px; color: #94a3b8; margin: 0; }

/* ===== 安全操作卡 ===== */
.action-card { padding: 20px 24px; }
.action-card-inner { display: flex; align-items: center; justify-content: space-between; gap: 16px; }
.action-info { display: flex; align-items: center; gap: 14px; }
.action-icon {
  width: 44px; height: 44px;
  border-radius: 12px;
  background: rgba(239,68,68,0.08);
  color: #ef4444;
  display: flex; align-items: center; justify-content: center;
  flex-shrink: 0;
}
.action-info h3 { font-size: 15px; font-weight: 700; color: #0f172a; margin: 0 0 2px; }
.action-info p { font-size: 12px; color: #94a3b8; margin: 0; }

/* ===== 按钮 ===== */
.btn-primary {
  background: linear-gradient(135deg, #10b981, #059669) !important;
  border: none !important;
  border-radius: 10px;
  font-weight: 600;
  color: white !important;
  height: 40px;
  padding: 0 24px;
  transition: all 0.2s;
}
.btn-primary:hover { transform: translateY(-1px); box-shadow: 0 4px 14px rgba(16,185,129,0.3); }
.btn-primary.warn { background: linear-gradient(135deg, #f59e0b, #d97706) !important; }
.btn-primary.warn:hover { box-shadow: 0 4px 14px rgba(245,158,11,0.3); }
.btn-danger {
  background: rgba(239,68,68,0.08) !important;
  border: 1px solid rgba(239,68,68,0.25) !important;
  border-radius: 10px;
  font-weight: 600;
  color: #ef4444 !important;
  height: 40px;
  padding: 0 20px;
  display: flex;
  align-items: center;
  gap: 6px;
  transition: all 0.2s;
  flex-shrink: 0;
}
.btn-danger:hover { background: rgba(239,68,68,0.14) !important; box-shadow: 0 4px 14px rgba(239,68,68,0.15); }

.form-action { margin-top: 4px; margin-bottom: 0; }

:deep(.custom-input .el-input__wrapper) {
  border-radius: 10px !important;
  border: 1.5px solid #e2e8f0 !important;
  box-shadow: none !important;
  transition: all 0.2s;
}
:deep(.custom-input .el-input__wrapper:hover) { border-color: #10b981 !important; }
:deep(.custom-input .el-input__wrapper.is-focus) {
  border-color: #10b981 !important;
  box-shadow: 0 0 0 3px rgba(16,185,129,0.1) !important;
}
</style>
