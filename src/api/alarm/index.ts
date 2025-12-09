import request from '@/utils/request'
import { AxiosPromise } from 'axios'
import { AlarmQuery, AlarmVO } from './types'

export const listAlarm = (query?: AlarmQuery): AxiosPromise<AlarmVO[]> => {
  return request({
    url: '/alarm/list',
    method: 'get',
    params: query,
  })
}

/**
 * 查询流程alarm表达式定义详细
 * @param id
 */
export const getAlarm = (id: string | number): AxiosPromise<AlarmVO> => {
  return request({
    url: '/alarm/' + id,
    method: 'get',
  })
}

/**
 * 新增流程alarm表达式定义
 * @param data
 */
export const addAlarm = (data: Partial<AlarmVO>) => {
  return request({
    url: '/alarm',
    method: 'post',
    data: data,
  })
}

/**
 * 修改流程alarm表达式定义
 * @param data
 */
export const updateAlarm = (data: Partial<AlarmVO>) => {
  return request({
    url: '/alarm',
    method: 'put',
    data: data,
  })
}

/**
 * 删除流程alarm表达式定义
 * @param id
 */
export const delAlarm = (id: string | number | Array<string | number>) => {
  return request({
    url: '/alarm/' + id,
    method: 'delete',
  })
}
