export interface AlarmVO {
  id: string
  name: string
  tempThreshold: number
  errorMargin: number
  devices: string[]
  desc: string
  createBy: string
  createTime: string
}

export interface AlarmForm extends BaseEntity {
  id?: string
  name?: string
  tempThreshold?: number
  errorMargin?: number
  devices?: string[]
  desc?: string
}

export interface AlarmQuery extends PageQuery {
  name?: string
  tempThreshold?: number
  deviceId?: string
  createBy?: string
  createTimeRange?: string[]
}
