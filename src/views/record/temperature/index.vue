<template>
  <div class="p-2">
    <transition
      :enter-active-class="proxy?.animate.searchAnimate.enter"
      :leave-active-class="proxy?.animate.searchAnimate.leave"
    >
      <div v-show="showSearch" class="mb-[10px]">
        <el-card shadow="hover">
          <el-form ref="queryFormRef" :model="queryParams" :inline="true">
            <el-form-item label="场号" prop="yard">
              <el-input
                v-model="queryParams.yard"
                placeholder="请输入"
                clearable
                @keyup.enter="handleQuery"
              />
            </el-form-item>
            <el-form-item label="贝位号" prop="bay">
              <el-input
                v-model.number="queryParams.bay"
                placeholder="请输入"
                clearable
                @keyup.enter="handleQuery"
              />
            </el-form-item>
            <el-form-item label="层号" prop="layer">
              <el-input
                v-model.number="queryParams.layer"
                placeholder="请输入"
                clearable
                @keyup.enter="handleQuery"
              />
            </el-form-item>
            <el-form-item label="箱号" prop="containerNo">
              <el-input
                v-model="queryParams.containerNo"
                placeholder="请输入"
                clearable
                @keyup.enter="handleQuery"
              />
            </el-form-item>
            <el-form-item label="检测状态" prop="isTempDetected">
              <el-select
                v-model="queryParams.isTempDetected"
                clearable
                @keyup.enter="handleQuery"
              >
                <el-option key="true" label="正常" :value="true" />
                <el-option key="false" label="异常" :value="false" />
              </el-select>
            </el-form-item>
            <el-form-item label="识别状态" prop="isOCRDetected">
              <el-select
                v-model="queryParams.isOCRDetected"
                clearable
                @keyup.enter="handleQuery"
              >
                <el-option key="true" label="识别正确" :value="true" />
                <el-option key="false" label="识别错误" :value="false" />
              </el-select>
            </el-form-item>
            <el-form-item label="确认状态" prop="isConfirmed">
              <el-select
                v-model="queryParams.isConfirmed"
                clearable
                @keyup.enter="handleQuery"
              >
                <el-option key="true" label="已确认" :value="true" />
                <el-option key="false" label="未确认" :value="false" />
              </el-select>
            </el-form-item>
            <el-form-item label="选择时间" prop="timeRange">
              <el-date-picker
                v-model="queryParams.timeRange"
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
              :disabled="multiple"
              @click="() => handleConfirm()"
              v-hasPermi="['temperature:execute']"
              >一键确认</el-button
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
        :data="temperatureList"
        @selection-change="handleSelectionChange"
      >
        <el-table-column type="selection" width="55" align="center" />
        <el-table-column label="堆场号" align="center">
          <template #default="scope">
            <span>{{ scope.row.yard || '-' }}</span>
          </template>
        </el-table-column>
        <el-table-column label="贝位号" align="center">
          <template #default="scope">
            {{ scope.row.bay || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="层号" align="center">
          <template #default="scope">
            {{ scope.row.layer || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="检测温度" align="center">
          <template #default="scope">
            {{ scope.row.actualTemp || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="设定温度" align="center">
          <template #default="scope">
            {{ scope.row.setTemp || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="图片" align="center">
          <template #default="scope">
            <el-image
              :src="scope.row.img"
              style="width: 100%; height: 50px"
              :preview-src-list="[scope.row.img]"
              :fit="'cover'"
            />
          </template>
        </el-table-column>
        <el-table-column label="记录时间" align="center">
          <template #default="scope">
            {{ scope.row.recordedAt || '-' }}
          </template>
        </el-table-column>
        <el-table-column label="温度检测状态" align="center">
          <template #default="scope">
            <el-tag v-if="scope.row.isTempDetected" type="primary" effect="dark"
              >正常</el-tag
            >
            <el-tag v-else type="warning" effect="dark">异常</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="识别状态" align="center">
          <template #default="scope">
            <el-tag v-if="scope.row.isOCRDetected" type="success" effect="dark"
              ><el-icon><CircleCheck /></el-icon>识别正确</el-tag
            >
            <el-tag v-else type="danger" effect="dark"
              ><el-icon><CircleClose /></el-icon>识别错误</el-tag
            >
          </template>
        </el-table-column>
        <el-table-column label="确认状态" align="center">
          <template #default="scope">
            <el-tag v-if="scope.row.isConfirmed" type="success">已确认</el-tag>
            <el-tag v-else type="danger">未确认</el-tag>
          </template>
        </el-table-column>
        <el-table-column
          label="操作"
          align="center"
          class-name="small-padding fixed-width"
        >
          <template #default="scope">
            <el-button
              link
              type="primary"
              :disabled="scope.row.isConfirmed"
              @click="handleConfirm(scope.row)"
              v-hasPermi="['workflow:spel:edit']"
              >确认</el-button
            >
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
  </div>
</template>

<script setup name="Temperature" lang="ts">
import { TemperatureVO, TemperatureQuery } from '@/api/record/temperature/types'
import {
  getTemperature,
  listTemperature,
  confirmTemperature,
} from '@/api/record/temperature'

const { proxy } = getCurrentInstance() as ComponentInternalInstance

const temperatureList = ref<TemperatureVO[]>([])
const loading = ref(true)
const showSearch = ref(true)
const ids = ref<Array<string | number>>([])
const single = ref(true)
const multiple = ref(true)
const total = ref(0)

const queryFormRef = ref<ElFormInstance>()

const data = reactive<PageData<null, TemperatureQuery>>({
  form: null,
  queryParams: {
    pageNum: 1,
    pageSize: 10,
  },
  rules: {},
})

const { queryParams } = toRefs(data)

/** 查询记录列表 */
const getList = async () => {
  loading.value = true
  const res = await listTemperature(queryParams.value)
  console.log(res)
  temperatureList.value = res.rows
  total.value = res.total
  loading.value = false
}

const handleConfirm = async (row?: TemperatureVO) => {
  const _ids = row ? [row.id] : ids.value
  await confirmTemperature(_ids)
  proxy?.$modal.msgSuccess('确认成功')
  await getList()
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
const handleSelectionChange = (selection: TemperatureVO[]) => {
  ids.value = selection.map((item) => item.id)
  single.value = selection.length != 1
  multiple.value = !selection.length
}

onMounted(() => {
  getList()
})
</script>
