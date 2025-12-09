<template>
  <div class="p-2">
    <transition
      :enter-active-class="proxy?.animate.searchAnimate.enter"
      :leave-active-class="proxy?.animate.searchAnimate.leave"
    >
      <div v-show="showSearch" class="mb-[10px]">
        <el-card shadow="hover">
          <el-form ref="queryFormRef" :model="queryParams" :inline="true">
            <el-form-item label="设备编号" prop="id">
              <el-input
                v-model="queryParams.id"
                placeholder="请输入"
                clearable
                @keyup.enter="handleQuery"
              />
            </el-form-item>
            <el-form-item label="设备名称" prop="name">
              <el-input
                v-model="queryParams.name"
                placeholder="请输入"
                clearable
                @keyup.enter="handleQuery"
              />
            </el-form-item>
            <el-form-item label="设备种类" prop="type">
              <el-select
                v-model="queryParams.type"
                clearable
                @keyup.enter="handleQuery"
              >
                <el-option
                  v-for="item in deviceOption.types"
                  :key="item.value"
                  :label="item.label ?? item.value"
                  :value="item.value"
                />
              </el-select>
            </el-form-item>
            <el-form-item label="厂商" prop="vendor">
              <el-select
                v-model="queryParams.vendor"
                clearable
                @keyup.enter="handleQuery"
              >
                <el-option
                  v-for="item in deviceOption.vendors"
                  :key="item.value"
                  :label="item.label ?? item.value"
                  :value="item.value"
                />
              </el-select>
            </el-form-item>
            <el-form-item label="设备型号" prop="model">
              <el-input
                v-model="queryParams.model"
                placeholder="请输入"
                clearable
                @keyup.enter="handleQuery"
              />
            </el-form-item>
            <el-form-item label="设备状态" prop="isNormal">
              <el-select
                v-model="queryParams.isNormal"
                clearable
                @keyup.enter="handleQuery"
              >
                <el-option key="true" label="正常" :value="true" />
                <el-option key="false" label="故障" :value="false" />
              </el-select>
            </el-form-item>
            <el-form-item label="物理状态" prop="isEnabled">
              <el-select
                v-model="queryParams.isEnabled"
                clearable
                @keyup.enter="handleQuery"
              >
                <el-option key="true" label="启用" :value="true" />
                <el-option key="false" label="停用" :value="false" />
              </el-select>
            </el-form-item>
            <el-form-item label="信号状态" prop="isOnline">
              <el-select
                v-model="queryParams.isOnline"
                clearable
                @keyup.enter="handleQuery"
              >
                <el-option key="true" label="在线" :value="true" />
                <el-option key="false" label="离线" :value="false" />
              </el-select>
            </el-form-item>
            <el-form-item label="堆场" prop="yard">
              <el-select
                v-model="queryParams.yard"
                clearable
                @keyup.enter="handleQuery"
              >
                <el-option
                  v-for="item in deviceOption.yards"
                  :key="item.value"
                  :label="item.label ?? item.value"
                  :value="item.value"
                />
              </el-select>
            </el-form-item>
            <el-form-item label="贝位" prop="bay">
              <el-select
                v-model="queryParams.bay"
                clearable
                @keyup.enter="handleQuery"
              >
                <el-option
                  v-for="item in deviceOption.bays"
                  :key="item.value"
                  :label="item.label ?? item.value"
                  :value="item.value"
                />
              </el-select>
            </el-form-item>
            <el-form-item label="楼层" prop="floor">
              <el-select
                v-model="queryParams.floor"
                clearable
                @keyup.enter="handleQuery"
              >
                <el-option
                  v-for="item in deviceOption.floors"
                  :key="item.value"
                  :label="item.label ?? item.value"
                  :value="item.value"
                />
              </el-select>
            </el-form-item>
            <el-form-item label="设备 IP" prop="ip">
              <el-input
                v-model="queryParams.ip"
                placeholder="请输入"
                clearable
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
              v-hasPermi="['device:add']"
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
              v-hasPermi="['device:edit']"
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
              v-hasPermi="['device:remove']"
              >删除</el-button
            >
          </el-col>
          <el-col :span="1.5">
            <el-button
              type="primary"
              :disabled="multiple"
              @click="console.log"
              v-hasPermi="['device:execute']"
              >立即执行</el-button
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
        :data="deviceList"
        @selection-change="handleSelectionChange"
      >
        <el-table-column type="selection" width="55" align="center" />
        <el-table-column label="设备编号" align="center">
          <template #default="scope">
            <span>{{ scope.row.id || '-' }}</span>
          </template>
        </el-table-column>
        <el-table-column label="设备名称" align="center">
          <template #default="scope">
            {{ scope.row.name || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="厂商" align="center">
          <template #default="scope">
            {{ scope.row.vendor || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="设备型号" align="center">
          <template #default="scope">
            {{ scope.row.model || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="设备状态" align="center">
          <template #default="scope">
            {{ scope.row.isNormal ? '正常' : '故障' }}
          </template>
        </el-table-column>
        <el-table-column label="管理状态" align="center">
          <template #default="scope">
            {{ scope.row.isEnabled ? '启用' : '停用' }}
          </template>
        </el-table-column>
        <el-table-column label="信号状态" align="center">
          <template #default="scope">
            {{ scope.row.isNormal ? '在线' : '离线' }}
          </template>
        </el-table-column>
        <el-table-column label="堆场" align="center">
          <template #default="scope">
            {{ scope.row.yard }}
          </template>
        </el-table-column>
        <el-table-column label="贝位" align="center">
          <template #default="scope">
            {{ scope.row.bay }}
          </template>
        </el-table-column>
        <el-table-column label="楼层" align="center">
          <template #default="scope">
            {{ scope.row.floor }}
          </template>
        </el-table-column>
        <el-table-column label="设备状态" align="center">
          <template #default="scope">
            {{ scope.row.isNormal ? '正常' : '故障' }}
          </template>
        </el-table-column>
        <el-table-column label="设备 IP" align="center">
          <template #default="scope">
            {{ scope.row.ip }}
          </template>
        </el-table-column>
        <el-table-column
          label="操作"
          align="center"
          width="160px"
          class-name="small-padding fixed-width"
        >
          <template #default="scope">
            <div>
              <el-button
                link
                type="primary"
                icon="View"
                @click="handleUpdate(scope.row)"
                v-hasPermi="['workflow:spel:edit']"
                >查看</el-button
              >
              <el-button
                link
                type="primary"
                icon="Edit"
                @click="handleUpdate(scope.row)"
                v-hasPermi="['workflow:spel:edit']"
                >编辑</el-button
              >
            </div>
            <div>
              <el-button
                link
                type="danger"
                icon="Delete"
                @click="handleDelete(scope.row)"
                v-hasPermi="['workflow:spel:remove']"
                >删除</el-button
              >
              <el-button
                link
                type="success"
                icon="Operation"
                @click="handleDelete(scope.row)"
                v-hasPermi="['workflow:spel:remove']"
                >控制</el-button
              >
            </div>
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
        ref="deviceFormRef"
        :model="form"
        :rules="rules"
        label-width="100px"
      >
        <el-form-item label="设备编号" prop="id">
          <el-input v-model="form.id" placeholder="请输入" />
        </el-form-item>
        <el-form-item label="设备名称" prop="name">
          <el-input v-model="form.name" placeholder="请输入" />
        </el-form-item>
        <el-form-item label="设备种类" prop="type">
          <el-select v-model="form.type" clearable @keyup.enter="handleQuery">
            <el-option
              v-for="item in deviceOption.types"
              :key="item.value"
              :label="item.label ?? item.value"
              :value="item.value"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="厂商" prop="vendor">
          <el-select v-model="form.vendor" clearable @keyup.enter="handleQuery">
            <el-option
              v-for="item in deviceOption.vendors"
              :key="item.value"
              :label="item.label ?? item.value"
              :value="item.value"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="设备型号" prop="model">
          <el-input v-model="form.model" placeholder="请输入" />
        </el-form-item>
        <el-form-item label="设备状态" prop="isNormal">
          <el-select
            v-model="form.isNormal"
            clearable
            @keyup.enter="handleQuery"
          >
            <el-option key="true" label="正常" :value="true" />
            <el-option key="false" label="故障" :value="false" />
          </el-select>
        </el-form-item>
        <el-form-item label="物理状态" prop="isEnabled">
          <el-select
            v-model="form.isEnabled"
            clearable
            @keyup.enter="handleQuery"
          >
            <el-option key="true" label="启用" :value="true" />
            <el-option key="false" label="停用" :value="false" />
          </el-select>
        </el-form-item>
        <el-form-item label="信号状态" prop="isOnline">
          <el-select
            v-model="form.isOnline"
            clearable
            @keyup.enter="handleQuery"
          >
            <el-option key="true" label="在线" :value="true" />
            <el-option key="false" label="离线" :value="false" />
          </el-select>
        </el-form-item>
        <el-form-item label="堆场" prop="yard">
          <el-select v-model="form.yard" clearable @keyup.enter="handleQuery">
            <el-option
              v-for="item in deviceOption.yards"
              :key="item.value"
              :label="item.label ?? item.value"
              :value="item.value"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="贝位" prop="bay">
          <el-select v-model="form.bay" clearable @keyup.enter="handleQuery">
            <el-option
              v-for="item in deviceOption.bays"
              :key="item.value"
              :label="item.label ?? item.value"
              :value="item.value"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="楼层" prop="floor">
          <el-select v-model="form.floor" clearable @keyup.enter="handleQuery">
            <el-option
              v-for="item in deviceOption.floors"
              :key="item.value"
              :label="item.label ?? item.value"
              :value="item.value"
            />
          </el-select>
        </el-form-item>
        <el-form-item label="设备 IP" prop="ip">
          <el-input
            v-model="form.ip"
            placeholder="请输入"
            clearable
            @keyup.enter="handleQuery"
          />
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

<script setup name="Device" lang="ts">
import {
  DeviceVO,
  DeviceQuery,
  DeviceForm,
  DeviceOption,
} from '@/api/device/types'
import {
  addDevice,
  delDevice,
  getDevice,
  getDeviceOptions,
  listDevice,
  updateDevice,
} from '@/api/device'

const { proxy } = getCurrentInstance() as ComponentInternalInstance

const deviceList = ref<DeviceVO[]>([])
const deviceOption = ref<DeviceOption>({})
const buttonLoading = ref(false)
const loading = ref(true)
const showSearch = ref(true)
const ids = ref<Array<string | number>>([])
const single = ref(true)
const multiple = ref(true)
const total = ref(0)

const queryFormRef = ref<ElFormInstance>()
const deviceFormRef = ref<ElFormInstance>()

const dialog = reactive<DialogOption>({
  visible: false,
  title: '',
})

const initFormData: DeviceForm = {}
const data = reactive<PageData<DeviceForm, DeviceQuery>>({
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

const getOption = async () => {
  const res = await getDeviceOptions()
  deviceOption.value = res.data
}

/** 查询设备列表 */
const getList = async () => {
  loading.value = true
  const res = await listDevice(queryParams.value)
  console.log(res)
  deviceList.value = res.rows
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
  deviceFormRef.value?.resetFields()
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
const handleSelectionChange = (selection: DeviceVO[]) => {
  ids.value = selection.map((item) => item.id)
  single.value = selection.length != 1
  multiple.value = !selection.length
}

/** 新增按钮操作 */
const handleAdd = () => {
  reset()
  dialog.visible = true
  dialog.title = '添加设备配置'
}

/** 修改按钮操作 */
const handleUpdate = async (row?: DeviceVO) => {
  reset()
  const _id = row?.id || ids.value[0]
  const res = await getDevice(_id)
  Object.assign(form.value, res.data)
  dialog.visible = true
  dialog.title = '修改设备配置'
}

/** 提交按钮 */
const submitForm = () => {
  deviceFormRef.value?.validate(async (valid: boolean) => {
    if (valid) {
      buttonLoading.value = true
      if (form.value.id) {
        await updateDevice(form.value).finally(
          () => (buttonLoading.value = false)
        )
      } else {
        await addDevice(form.value).finally(() => (buttonLoading.value = false))
      }
      proxy?.$modal.msgSuccess('操作成功')
      dialog.visible = false
      await getList()
    }
  })
}

/** 删除按钮操作 */
const handleDelete = async (row?: DeviceVO) => {
  const _ids = row?.id || ids.value
  await proxy?.$modal
    .confirm('是否确认删除设备配置编号为"' + _ids + '"的数据项？')
    .finally(() => (loading.value = false))
  await delDevice(_ids)
  proxy?.$modal.msgSuccess('删除成功')
  await getList()
}

onMounted(() => {
  getOption()
  getList()
})
</script>
