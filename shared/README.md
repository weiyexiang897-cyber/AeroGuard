每行一条 JSON。flight_id 为航次编号，timestamp_us 为航次开始后的微秒数，同一数据流严格递增。altitude_m 为相对起点高度，rssi_dbm 为接收信号强度，缺失填 null。source 取 synthetic、simulation 或 real，回放保留原始来源。
