export interface TemperatureVO {
  id: string
  yard: string
  bay: number
  layer: number
  containerNo: string
  actualTemp: number
  setTemp: number
  img: string
  recordedAt: string
  isTempDetected: boolean
  isOCRDetected: boolean
  isConfirmed: boolean
}

export interface TemperatureQuery extends PageQuery {
  yard?: string
  bay?: number
  layer?: number
  containerNo?: string
  isTempDetected?: boolean
  isOCRDetected?: boolean
  isConfirmed?: boolean
  timeRange?: [string, string]
}
