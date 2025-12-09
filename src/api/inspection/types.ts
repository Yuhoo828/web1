export interface InspectionVO {
  id: string
  name: string
  deviceId: string
  isEnabled: boolean
  weekdays: Array<number>
  executionTime: [string, string]
}

export interface InspectionForm extends BaseEntity {
  id?: string
  name?: string
  deviceId?: string
  isEnabled?: boolean
  weekdays?: Array<number>
  executionTime?: [string, string]
}

export interface InspectionQuery extends PageQuery {
  id?: string
  name?: string
  deviceId?: string
  isEnabled?: boolean
}
