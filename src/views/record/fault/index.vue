<template>
  <div class="p-2">
    <transition
      :enter-active-class="proxy?.animate.searchAnimate.enter"
      :leave-active-class="proxy?.animate.searchAnimate.leave"
    >
      <div v-show="showSearch" class="mb-[10px]">
        <el-card shadow="hover">
          <el-form ref="queryFormRef" :model="queryParams" :inline="true">
            <el-form-item label="故障类型" prop="type">
              <el-select
                v-model="queryParams.type"
                clearable
                @keyup.enter="handleQuery"
              >
                <el-option
                  v-for="item in ['硬件', '软件']"
                  :key="item"
                  :label="item"
                  :value="item"
                />
              </el-select>
            </el-form-item>
            <el-form-item label="设备编号" prop="deviceId">
              <el-input
                v-model="queryParams.deviceId"
                placeholder="请输入"
                clearable
                @keyup.enter="handleQuery"
              />
            </el-form-item>
            <el-form-item label="设备名称" prop="deviceName">
              <el-input
                v-model="queryParams.deviceName"
                placeholder="请输入"
                clearable
                @keyup.enter="handleQuery"
              />
            </el-form-item>
            <el-form-item label="故障地点" prop="location">
              <el-input
                v-model="queryParams.location"
                placeholder="请输入"
                clearable
                @keyup.enter="handleQuery"
              />
            </el-form-item>
            <el-form-item label="处理状态" prop="type">
              <el-select
                v-model="queryParams.resolveState"
                clearable
                @keyup.enter="handleQuery"
              >
                <el-option
                  v-for="item in ['误报', '已处理', '未处理']"
                  :key="item"
                  :label="item"
                  :value="item"
                />
              </el-select>
            </el-form-item>
            <el-form-item label="选择时间" prop="timeRange">
              <el-date-picker
                v-model="queryParams.createTimeRange"
                type="datetimerange"
                range-separator="至"
                start-placeholder="开始日期"
                end-placeholder="结束日期"
                value-format="YYYY-MM-DD HH:mm:ss"
                @keyup.enter="handleQuery"
              />
            </el-form-item>
            <el-form-item>
              <el-button type="primary" icon="Search" @click="handleQuery"
                >搜索</el-button
              >
              <el-button icon="Refresh" @click="resetQuery">重置</el-button>
            </el-form-item>
          </el-form>
        </el-card>
      </div>
    </transition>

    <el-card shadow="never">
      <template #header>
        <el-row :gutter="10" class="mb8">
          <el-col :span="1.5">
            <el-button
              type="primary"
              plain
              icon="Plus"
              @click="() => handleResolve()"
              v-hasPermi="['fault:resolve']"
              >一键处理</el-button
            >
          </el-col>
          <right-toolbar
            v-model:showSearch="showSearch"
            @queryTable="getList"
          ></right-toolbar>
        </el-row>
      </template>

      <el-table
        v-loading="loading"
        border
        :data="faultList"
        @selection-change="handleSelectionChange"
      >
        <el-table-column type="selection" width="55" align="center" />
        <el-table-column label="故障编号" align="center">
          <template #default="scope">
            <span>{{ scope.row.id || '-' }}</span>
          </template>
        </el-table-column>
        <el-table-column label="故障类型" align="center">
          <template #default="scope">
            {{ scope.row.type || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="设备编号" align="center">
          <template #default="scope">
            {{ scope.row.deviceId || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="设备名称" width="80" align="center">
          <template #default="scope">
            {{ scope.row.deviceName || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="故障地点" width="80" align="center">
          <template #default="scope">
            {{ scope.row.location || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="故障信息" width="80" align="center">
          <template #default="scope">
            {{ scope.row.msg || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="故障时间" width="80" align="center">
          <template #default="scope">
            {{ scope.row.time || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="处理状态" width="80" align="center">
          <template #default="scope">
            {{ scope.row.resolveState || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="备注" width="80" align="center">
          <template #default="scope">
            {{ scope.row.remark || '-' }}
          </template>
        </el-table-column>
        <el-table-column
          label="操作"
          align="center"
          class-name="small-padding fixed-width"
        >
          <template #default="scope">
            <el-tooltip content="修改" placement="top">
              <el-button
                link
                type="primary"
                icon="Edit"
                @click="handleResolve(scope.row)"
                v-hasPermi="['workflow:spel:edit']"
              ></el-button>
            </el-tooltip>
          </template>
        </el-table-column>
      </el-table>

      <pagination
        v-show="total > 0"
        :total="total"
        v-model:page="queryParams.pageNum"
        v-model:limit="queryParams.pageSize"
        @pagination="getList"
      />
    </el-card>
    <el-dialog
      :title="dialog.title"
      v-model="dialog.visible"
      width="550px"
      append-to-body
    >
      <el-form
        ref="faultFormRef"
        :model="form"
        :rules="rules"
        label-width="100px"
      >
        <el-form-item label="处理状态" prop="type">
          <el-select v-model="form.resolveState">
            <el-option
              v-for="item in ['误报', '已处理', '未处理']"
              :key="item"
              :label="item"
              :value="item"
            />
          </el-select>
          <template #label>
            <span>
              <el-tooltip content="处理状态" placement="top">
                <el-icon><question-filled /></el-icon>
              </el-tooltip>
              处理状态
            </span>
          </template>
        </el-form-item>
      </el-form>
      <template #footer>
        <div class="dialog-footer">
          <el-button :loading="buttonLoading" type="primary" @click="submitForm"
            >确 定</el-button
          >
          <el-button @click="cancel">取 消</el-button>
        </div>
      </template>
    </el-dialog>
  </div>
</template>

<script setup name="Fault" lang="ts">
import { FaultVO, FaultForm, FaultQuery } from '@/api/record/fault/types'
import {
  addFault,
  delFault,
  getFault,
  listFault,
  updateFault,
} from '@/api/record/fault'

const { proxy } = getCurrentInstance() as ComponentInternalInstance

const faultList = ref<FaultVO[]>([])
const buttonLoading = ref(false)
const loading = ref(true)
const showSearch = ref(true)
const ids = ref<Array<string | number>>([])
const single = ref(true)
const multiple = ref(true)
const total = ref(0)

const queryFormRef = ref<ElFormInstance>()
const faultFormRef = ref<ElFormInstance>()

const dialog = reactive<DialogOption>({
  visible: false,
  title: '',
})

const initFormData: FaultForm = {
  ids: [],
  resolveState: undefined,
}
const data = reactive<PageData<FaultForm, FaultQuery>>({
  form: { ...initFormData },
  queryParams: {
    pageNum: 1,
    pageSize: 10,
  },
  rules: {
    id: [{ required: true, message: '编号不能为空', trigger: 'change' }],
  },
})

const { queryParams, form, rules } = toRefs(data)

/** 查询记录列表 */
const getList = async () => {
  loading.value = true
  const res = await listFault(queryParams.value)
  console.log(res)
  faultList.value = res.rows
  total.value = res.total
  loading.value = false
}

/** 取消按钮 */
const cancel = () => {
  reset()
  dialog.visible = false
}

/** 表单重置 */
const reset = () => {
  form.value = { ...initFormData }
  faultFormRef.value?.resetFields()
}

/** 搜索按钮操作 */
const handleQuery = () => {
  queryParams.value.pageNum = 1
  getList()
}

/** 重置按钮操作 */
const resetQuery = () => {
  queryFormRef.value?.resetFields()
  handleQuery()
}

/** 多选框选中数据 */
const handleSelectionChange = (selection: FaultVO[]) => {
  ids.value = selection.map((item) => item.id)
  single.value = selection.length != 1
  multiple.value = !selection.length
}

/** 修改按钮操作 */
const handleResolve = async (row?: FaultVO) => {
  reset()
  if (row) {
    const res = await getFault(row.id)
    form.value.resolveState = res.data.resolveState
    form.value.ids = [row.id]
  } else {
    form.value.ids = ids.value
  }
  dialog.visible = true
  dialog.title = '修改记录配置'
}

/** 提交按钮 */
const submitForm = () => {
  faultFormRef.value?.validate(async (valid: boolean) => {
    if (valid) {
      buttonLoading.value = true
      await updateFault(form.value).finally(() => (buttonLoading.value = false))
      proxy?.$modal.msgSuccess('操作成功')
      dialog.visible = false
      await getList()
    }
  })
}

onMounted(() => {
  getList()
})
</script>
