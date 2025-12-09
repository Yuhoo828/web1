export interface FaultVO {
  id: string
  type: string
  deviceId: string
  deviceName: string
  location: string
  msg: string
  createTime: string
  resolveState: string
  remark: string
}

export interface FaultForm {
  ids: (string | number)[]
  resolveState: string
}

export interface FaultQuery extends PageQuery {
  type?: string
  deviceId?: string
  deviceName?: string
  location?: string
  msg?: string
  resolveState?: string
  createTimeRange?: [string, string]
}
