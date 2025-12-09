export interface DeviceVO {
  id: string
  name: string
  type: string
  vendor: string
  model: string
  isNormal: boolean
  isEnabled: boolean
  isOnline: boolean
  yard: string
  bay: number
  floor: number
  ip: string
}

export interface DeviceOption {
  types?: Option<number>[]
  vendors?: Option<number>[]
  yards?: Option<number>[]
  bays?: Option<number>[]
  floors?: Option<number>[]
}

export interface DeviceForm extends BaseEntity {
  id?: string
  name?: string
  type?: string
  vendor?: string
  model?: string
  isNormal?: boolean
  isEnabled?: boolean
  isOnline?: boolean
  yard?: string
  bay?: number
  floor?: number
  ip?: string
}

export interface DeviceQuery extends PageQuery {
  id?: string
  name?: string
  type?: string
  vendor?: string
  model?: string
  isNormal?: boolean
  isEnabled?: boolean
  isOnline?: boolean
  yard?: string
  bay?: number
  floor?: number
  ip?: string
}
