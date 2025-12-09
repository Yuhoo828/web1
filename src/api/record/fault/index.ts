import request from '@/utils/request'
import { AxiosPromise } from 'axios'
import { FaultQuery, FaultVO } from './types'

export const listFault = (query?: FaultQuery): AxiosPromise<FaultVO[]> => {
  return request({
    url: '/record/fault/list',
    method: 'get',
    params: query,
  })
}

/**
 * 查询流程fault表达式定义详细
 * @param id
 */
export const getFault = (id: string | number): AxiosPromise<FaultVO> => {
  return request({
    url: '/record/fault/' + id,
    method: 'get',
  })
}

/**
 * 新增流程fault表达式定义
 * @param data
 */
export const addFault = (data: Partial<FaultVO>) => {
  return request({
    url: '/record/fault',
    method: 'post',
    data: data,
  })
}

/**
 * 修改流程fault表达式定义
 * @param data
 */
export const updateFault = (data: Partial<FaultVO>) => {
  return request({
    url: '/record/fault',
    method: 'put',
    data: data,
  })
}

/**
 * 删除流程fault表达式定义
 * @param id
 */
export const delFault = (id: string | number | Array<string | number>) => {
  return request({
    url: '/record/fault/' + id,
    method: 'delete',
  })
}
