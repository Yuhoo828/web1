<template>
  <div class="p-2">
    <transition
      :enter-active-class="proxy?.animate.searchAnimate.enter"
      :leave-active-class="proxy?.animate.searchAnimate.leave"
    >
      <div v-show="showSearch" class="mb-[10px]">
        <el-card shadow="hover">
          <el-form ref="queryFormRef" :model="queryParams" :inline="true">
            <el-form-item label="巡检编号" prop="id">
              <el-input
                v-model="queryParams.id"
                placeholder="请输入"
                clearable
                @keyup.enter="handleQuery"
              />
            </el-form-item>
            <el-form-item label="巡检名称" prop="name">
              <el-input
                v-model="queryParams.name"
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
            <el-form-item label="状态" prop="isEnabled">
              <el-select
                v-model="queryParams.isEnabled"
                clearable
                @keyup.enter="handleQuery"
              >
                <el-option key="true" label="启用" :value="true" />
                <el-option key="false" label="禁用" :value="false" />
              </el-select>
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
              v-hasPermi="['inspection:add']"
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
              v-hasPermi="['inspection:edit']"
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
              v-hasPermi="['inspection:remove']"
              >删除</el-button
            >
          </el-col>
          <el-col :span="1.5">
            <el-button
              type="primary"
              :disabled="multiple"
              @click="console.log"
              v-hasPermi="['inspection:execute']"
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
        :data="inspectionList"
        @selection-change="handleSelectionChange"
      >
        <el-table-column type="selection" width="55" align="center" />
        <el-table-column label="ID" type="index" width="60" align="center">
          <template #default="scope">
            <span>{{
              (queryParams.pageNum - 1) * queryParams.pageSize +
              scope.$index +
              1
            }}</span>
          </template>
        </el-table-column>
        <el-table-column label="巡检编号" align="center">
          <template #default="scope">
            <span>{{ scope.row.id || '-' }}</span>
          </template>
        </el-table-column>
        <el-table-column label="巡检名称" align="center">
          <template #default="scope">
            {{ scope.row.name || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="设备编号" align="center">
          <template #default="scope">
            {{ scope.row.deviceId || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="状态" width="80" align="center">
          <template #default="scope">
            <el-switch
              :before-change="() => false"
              v-model="scope.row.isEnabled"
              style="
                --el-switch-on-color: #13ce66;
                --el-switch-off-color: #ff4949;
              "
            />
          </template>
        </el-table-column>
        <el-table-column label="星期信息" align="center" prop="weekdays">
          <template #default="scope">
            {{
              scope.row.weekdays
                .map(
                  (w: number) =>
                    `星期${['日', '一', '二', '三', '四', '五', '六'][w]}`
                )
                .join('、') || '-'
            }}
          </template>
        </el-table-column>
        <el-table-column label="执行时间" align="center" prop="executionTime">
          <template #default="scope">
            {{ scope.row.executionTime[0] }}-{{ scope.row.executionTime[1] }}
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
        ref="inspectionFormRef"
        :model="form"
        :rules="rules"
        label-width="100px"
      >
        <el-form-item label="巡检编号" prop="id">
          <el-input v-model="form.id" placeholder="请输入" />
          <template #label>
            <span>
              <el-tooltip content="巡检编号" placement="top">
                <el-icon><question-filled /></el-icon>
              </el-tooltip>
              巡检编号
            </span>
          </template>
        </el-form-item>
        <el-form-item label="巡检名称" prop="name">
          <el-input v-model="form.name" placeholder="请输入" />
          <template #label>
            <span>
              <el-tooltip content="组件中的巡检名称" placement="top">
                <el-icon><question-filled /></el-icon>
              </el-tooltip>
              巡检名称
            </span>
          </template>
        </el-form-item>
        <el-form-item label="设备编号" prop="deviceId">
          <el-input v-model="form.deviceId" placeholder="请输入" />
          <template #label>
            <span>
              <el-tooltip content="组件中的设备编号" placement="top">
                <el-icon><question-filled /></el-icon>
              </el-tooltip>
              设备编号
            </span>
          </template>
        </el-form-item>
        <el-form-item label="状态" prop="isEnabled">
          <el-switch v-model="form.isEnabled" placeholder="请输入" />
          <template #label>
            <span>
              <el-tooltip content="组件中的状态" placement="top">
                <el-icon><question-filled /></el-icon>
              </el-tooltip>
              状态
            </span>
          </template>
        </el-form-item>
        <el-form-item label="星期信息" prop="weekdays">
          <el-checkbox-group v-model="form.weekdays">
            <el-checkbox
              v-for="value in Array(7).keys()"
              :label="`星期${['日', '一', '二', '三', '四', '五', '六'][value]}`"
              :value="value"
            />
          </el-checkbox-group>
          <template #label>
            <span>
              <el-tooltip content="组件中的星期信息" placement="top">
                <el-icon><question-filled /></el-icon>
              </el-tooltip>
              星期信息
            </span>
          </template>
        </el-form-item>
        <el-form-item label="执行时间" prop="executionTime">
          <el-time-picker
            v-model="form.executionTime"
            is-range
            range-separator="至"
            value-format="HH:mm:ss"
            :change="console.log"
          />
          <template #label>
            <span>
              <el-tooltip content="组件中的执行时间" placement="top">
                <el-icon><question-filled /></el-icon>
              </el-tooltip>
              执行时间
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

<script setup name="Inspection" lang="ts">
import {
  InspectionVO,
  InspectionQuery,
  InspectionForm,
} from '@/api/inspection/types'
import {
  addInspection,
  delInspection,
  getInspection,
  listInspection,
  updateInspection,
} from '@/api/inspection'

const { proxy } = getCurrentInstance() as ComponentInternalInstance

const inspectionList = ref<InspectionVO[]>([])
const buttonLoading = ref(false)
const loading = ref(true)
const showSearch = ref(true)
const ids = ref<Array<string | number>>([])
const single = ref(true)
const multiple = ref(true)
const total = ref(0)

const queryFormRef = ref<ElFormInstance>()
const inspectionFormRef = ref<ElFormInstance>()

const dialog = reactive<DialogOption>({
  visible: false,
  title: '',
})

const initFormData: InspectionForm = {
  id: undefined,
  name: undefined,
  deviceId: undefined,
  isEnabled: false,
  weekdays: undefined,
  executionTime: undefined,
}
const data = reactive<PageData<InspectionForm, InspectionQuery>>({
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

/** 查询巡检列表 */
const getList = async () => {
  loading.value = true
  const res = await listInspection(queryParams.value)
  console.log(res)
  inspectionList.value = res.rows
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
  inspectionFormRef.value?.resetFields()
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
const handleSelectionChange = (selection: InspectionVO[]) => {
  ids.value = selection.map((item) => item.id)
  single.value = selection.length != 1
  multiple.value = !selection.length
}

/** 新增按钮操作 */
const handleAdd = () => {
  reset()
  dialog.visible = true
  dialog.title = '添加巡检配置'
}

/** 修改按钮操作 */
const handleUpdate = async (row?: InspectionVO) => {
  reset()
  const _id = row?.id || ids.value[0]
  const res = await getInspection(_id)
  Object.assign(form.value, res.data)
  dialog.visible = true
  dialog.title = '修改巡检配置'
}

/** 提交按钮 */
const submitForm = () => {
  inspectionFormRef.value?.validate(async (valid: boolean) => {
    if (valid) {
      buttonLoading.value = true
      if (form.value.id) {
        await updateInspection(form.value).finally(
          () => (buttonLoading.value = false)
        )
      } else {
        await addInspection(form.value).finally(
          () => (buttonLoading.value = false)
        )
      }
      proxy?.$modal.msgSuccess('操作成功')
      dialog.visible = false
      await getList()
    }
  })
}

/** 删除按钮操作 */
const handleDelete = async (row?: InspectionVO) => {
  const _ids = row?.id || ids.value
  await proxy?.$modal
    .confirm('是否确认删除巡检配置编号为"' + _ids + '"的数据项？')
    .finally(() => (loading.value = false))
  await delInspection(_ids)
  proxy?.$modal.msgSuccess('删除成功')
  await getList()
}

onMounted(() => {
  getList()
})
</script>
