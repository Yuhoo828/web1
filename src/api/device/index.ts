import request from '@/utils/request'
import { AxiosPromise } from 'axios'
import { DeviceOption, DeviceQuery, DeviceVO } from './types'

export const getDeviceOptions = (): AxiosPromise<DeviceOption> => {
  return request({
    url: '/device/option',
    method: 'get',
  })
}

export const listDevice = (query?: DeviceQuery): AxiosPromise<DeviceVO[]> => {
  return request({
    url: '/device/list',
    method: 'get',
    params: query,
  })
}

/**
 * 查询流程device表达式定义详细
 * @param id
 */
export const getDevice = (id: string | number): AxiosPromise<DeviceVO> => {
  return request({
    url: '/device/' + id,
    method: 'get',
  })
}

/**
 * 新增流程device表达式定义
 * @param data
 */
export const addDevice = (data: Partial<DeviceVO>) => {
  return request({
    url: '/device',
    method: 'post',
    data: data,
  })
}

/**
 * 修改流程device表达式定义
 * @param data
 */
export const updateDevice = (data: Partial<DeviceVO>) => {
  return request({
    url: '/device',
    method: 'put',
    data: data,
  })
}

/**
 * 删除流程device表达式定义
 * @param id
 */
export const delDevice = (id: string | number | Array<string | number>) => {
  return request({
    url: '/device/' + id,
    method: 'delete',
  })
}
