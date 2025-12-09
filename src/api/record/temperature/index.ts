import request from '@/utils/request'
import { AxiosPromise } from 'axios'
import { TemperatureQuery, TemperatureVO } from './types'

export const listTemperature = (
  query?: TemperatureQuery
): AxiosPromise<TemperatureVO[]> => {
  return request({
    url: '/record/temperature/list',
    method: 'get',
    params: query,
  })
}

/**
 * 查询流程temperature表达式定义详细
 * @param id
 */
export const getTemperature = (
  id: string | number
): AxiosPromise<TemperatureVO> => {
  return request({
    url: '/record/temperature/' + id,
    method: 'get',
  })
}

/**
 * 修改流程temperature表达式定义
 * @param data
 */
export const confirmTemperature = (ids: (string | number)[]) => {
  return request({
    url: '/record/temperature',
    method: 'put',
    data: {
      ids,
    },
  })
}
