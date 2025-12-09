<template>
  <div class="p-2">
    <transition
      :enter-active-class="proxy?.animate.searchAnimate.enter"
      :leave-active-class="proxy?.animate.searchAnimate.leave"
    >
      <div v-show="showSearch" class="mb-[10px]">
        <el-card shadow="hover">
          <el-form ref="queryFormRef" :model="queryParams" :inline="true">
            <el-form-item label="告警策略名称" prop="name">
              <el-input
                v-model="queryParams.name"
                placeholder="请输入"
                clearable
                @keyup.enter="handleQuery"
              />
            </el-form-item>
            <el-form-item label="告警温度阈值" prop="tempThreshold">
              <el-input
                v-model="queryParams.tempThreshold"
                placeholder="请输入"
                clearable
                @keyup.enter="handleQuery"
              />
            </el-form-item>
            <el-form-item label="设备编号" prop="deviceId">
              <el-input
                v-model="queryParams.deviceId"
                placeholder="请输入"
                clearable
                @keyup.enter="handleQuery"
              />
            </el-form-item>
            <el-form-item label="策略创建人" prop="createBy">
              <el-input
                v-model="queryParams.createBy"
                placeholder="请输入"
                clearable
                @keyup.enter="handleQuery"
              />
            </el-form-item>
            <el-form-item label="选择时间" prop="createTimeRange">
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
              @click="handleAdd"
              v-hasPermi="['alarm:add']"
              >新增</el-button
            >
          </el-col>
          <el-col :span="1.5">
            <el-button
              type="success"
              plain
              icon="Edit"
              :disabled="single"
              @click="handleUpdate()"
              v-hasPermi="['alarm:edit']"
              >修改</el-button
            >
          </el-col>
          <el-col :span="1.5">
            <el-button
              type="danger"
              plain
              icon="Delete"
              :disabled="multiple"
              @click="handleDelete()"
              v-hasPermi="['alarm:remove']"
              >删除</el-button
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
        :data="alarmList"
        @selection-change="handleSelectionChange"
      >
        <el-table-column type="selection" width="55" align="center" />
        <el-table-column label="告警策略编号" align="center">
          <template #default="scope">
            <span>{{ scope.row.id || '-' }}</span>
          </template>
        </el-table-column>
        <el-table-column label="告警策略名称" align="center">
          <template #default="scope">
            <span>{{ scope.row.name || '-' }}</span>
          </template>
        </el-table-column>
        <el-table-column label="告警温度阈值" align="center">
          <template #default="scope">
            <span>{{ scope.row.tempThreshold || '-' }}</span>
          </template>
        </el-table-column>
        <el-table-column label="偏差值" align="center">
          <template #default="scope">
            <span>{{ scope.row.errorMargin || '-' }}</span>
          </template>
        </el-table-column>
        <el-table-column label="适用设备" align="center">
          <template #default="scope">
            <span>{{ scope.row.devices.join('、') || '-' }}</span>
          </template>
        </el-table-column>
        <el-table-column label="策略描述" align="center">
          <template #default="scope">
            <span>{{ scope.row.desc || '-' }}</span>
          </template>
        </el-table-column>
        <el-table-column label="创建人" align="center">
          <template #default="scope">
            <span>{{ scope.row.createBy || '-' }}</span>
          </template>
        </el-table-column>
        <el-table-column label="创建时间" align="center">
          <template #default="scope">
            <span>{{ scope.row.createTime || '-' }}</span>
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
                @click="handleUpdate(scope.row)"
                v-hasPermi="['workflow:spel:edit']"
              ></el-button>
            </el-tooltip>
            <el-tooltip content="删除" placement="top">
              <el-button
                link
                type="primary"
                icon="Delete"
                @click="handleDelete(scope.row)"
                v-hasPermi="['workflow:spel:remove']"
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
        ref="alarmFormRef"
        :model="form"
        :rules="rules"
        label-width="120px"
      >
        <el-form-item label="告警策略编号" prop="id">
          <el-input v-model="form.id" placeholder="请输入" />
        </el-form-item>
        <el-form-item label="告警策略名称" prop="name">
          <el-input v-model="form.name" placeholder="请输入" />
        </el-form-item>
        <el-form-item label="告警温度阈值" prop="tempThreshold">
          <el-input v-model="form.tempThreshold" placeholder="请输入" />
        </el-form-item>
        <el-form-item label="偏差值" prop="errorMargin">
          <el-input v-model="form.errorMargin" placeholder="请输入" />
        </el-form-item>
        <el-form-item label="适用设备" prop="devices">
          <el-input-tag
            v-model="form.devices"
            trigger="Space"
            placeholder="请输入（空格分隔）"
          />
        </el-form-item>
        <el-form-item label="策略描述" prop="desc">
          <el-input v-model="form.desc" placeholder="请输入" />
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

<script setup name="Alarm" lang="ts">
import { AlarmVO, AlarmQuery } from '@/api/alarm/types'
import {
  addAlarm,
  delAlarm,
  getAlarm,
  listAlarm,
  updateAlarm,
} from '@/api/alarm'
import { AlarmForm } from '@/api/alarm/types'

const { proxy } = getCurrentInstance() as ComponentInternalInstance

const alarmList = ref<AlarmVO[]>([])
const buttonLoading = ref(false)
const loading = ref(true)
const showSearch = ref(true)
const ids = ref<Array<string | number>>([])
const single = ref(true)
const multiple = ref(true)
const total = ref(0)

const queryFormRef = ref<ElFormInstance>()
const alarmFormRef = ref<ElFormInstance>()

const dialog = reactive<DialogOption>({
  visible: false,
  title: '',
})

const initFormData: AlarmForm = {
  id: undefined,
  name: undefined,
  tempThreshold: undefined,
  errorMargin: undefined,
  devices: undefined,
  desc: undefined,
}
const data = reactive<PageData<AlarmForm, AlarmQuery>>({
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

/** 查询告警列表 */
const getList = async () => {
  loading.value = true
  const res = await listAlarm(queryParams.value)
  console.log(res)
  alarmList.value = res.rows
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
  alarmFormRef.value?.resetFields()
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
const handleSelectionChange = (selection: AlarmVO[]) => {
  ids.value = selection.map((item) => item.id)
  single.value = selection.length != 1
  multiple.value = !selection.length
}

/** 新增按钮操作 */
const handleAdd = () => {
  reset()
  dialog.visible = true
  dialog.title = '添加告警配置'
}

/** 修改按钮操作 */
const handleUpdate = async (row?: AlarmVO) => {
  reset()
  const _id = row?.id || ids.value[0]
  const res = await getAlarm(_id)
  Object.assign(form.value, res.data)
  dialog.visible = true
  dialog.title = '修改告警配置'
}

/** 提交按钮 */
const submitForm = () => {
  alarmFormRef.value?.validate(async (valid: boolean) => {
    if (valid) {
      buttonLoading.value = true
      if (form.value.id) {
        await updateAlarm(form.value).finally(
          () => (buttonLoading.value = false)
        )
      } else {
        await addAlarm(form.value).finally(() => (buttonLoading.value = false))
      }
      proxy?.$modal.msgSuccess('操作成功')
      dialog.visible = false
      await getList()
    }
  })
}

/** 删除按钮操作 */
const handleDelete = async (row?: AlarmVO) => {
  const _ids = row?.id || ids.value
  await proxy?.$modal
    .confirm('是否确认删除告警配置编号为"' + _ids + '"的数据项？')
    .finally(() => (loading.value = false))
  await delAlarm(_ids)
  proxy?.$modal.msgSuccess('删除成功')
  await getList()
}

onMounted(() => {
  getList()
})
</script>
