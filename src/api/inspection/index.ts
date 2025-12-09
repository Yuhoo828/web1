import request from '@/utils/request'
import { AxiosPromise } from 'axios'
import { InspectionQuery, InspectionVO } from './types'

export const listInspection = (
  query?: InspectionQuery
): AxiosPromise<InspectionVO[]> => {
  return request({
    url: '/inspection/list',
    method: 'get',
    params: query,
  })
}

/**
 * 查询流程inspection表达式定义详细
 * @param id
 */
export const getInspection = (
  id: string | number
): AxiosPromise<InspectionVO> => {
  return request({
    url: '/inspection/' + id,
    method: 'get',
  })
}

/**
 * 新增流程inspection表达式定义
 * @param data
 */
export const addInspection = (data: Partial<InspectionVO>) => {
  return request({
    url: '/inspection',
    method: 'post',
    data: data,
  })
}

/**
 * 修改流程inspection表达式定义
 * @param data
 */
export const updateInspection = (data: Partial<InspectionVO>) => {
  return request({
    url: '/inspection',
    method: 'put',
    data: data,
  })
}

/**
 * 删除流程inspection表达式定义
 * @param id
 */
export const delInspection = (id: string | number | Array<string | number>) => {
  return request({
    url: '/inspection/' + id,
    method: 'delete',
  })
}
