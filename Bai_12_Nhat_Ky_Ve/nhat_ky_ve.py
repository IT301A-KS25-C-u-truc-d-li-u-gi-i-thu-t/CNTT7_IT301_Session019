def merge_logs(log_a, log_b):
    i = j = dropped = 0
    merged = []
    seen = set()
    while i < len(log_a) or j < len(log_b):
        # Chọn A nếu cùng thời điểm hoặc B đã hết.
        if j == len(log_b) or (i < len(log_a) and log_a[i][0] <= log_b[j][0]):
            row = log_a[i]
            i += 1
        else:
            row = log_b[j]
            j += 1
        # Bỏ trùng theo mã giao dịch, kể cả phần đuôi.
        if row[1] in seen:
            dropped += 1
        else:
            seen.add(row[1])
            merged.append(row)
    return merged, dropped


def valid_tickets(log):
    active = {}
    warnings = []
    for time, code, kind, ticket in log:
        prefix = f'{time} {code}: '
        if kind == 'bán':
            if ticket in active:
                warnings.append(prefix + f'vé {ticket} đã bán')
            else:
                active[ticket] = None
        elif kind == 'hủy':
            if ticket not in active:
                warnings.append(prefix + f'hủy vé {ticket} chưa bán')
            else:
                del active[ticket]
        else:
            warnings.append(prefix + f'loại giao dịch lạ {kind}')
    return list(active), warnings


def report(log_a, log_b):
    merged, dropped = merge_logs(log_a, log_b)
    active, warnings = valid_tickets(merged)
    return [f'Giao dịch: {len(merged)} | Bỏ trùng: {dropped} | Vé còn hiệu lực: {len(active)}'] + [f'Cảnh báo {w}' for w in warnings]


A = [('07:00:05', 'G01', 'bán', 'V101'), ('07:00:09', 'G02', 'bán', 'V102'), ('07:02:00', 'G04', 'hủy', 'V101'), ('07:05:30', 'G06', 'hủy', 'V109')]
B = [('07:00:05', 'G01', 'bán', 'V101'), ('07:00:09', 'G03', 'bán', 'V103'), ('07:02:00', 'G04', 'hủy', 'V101'), ('07:03:10', 'G05', 'bán', 'V102'), ('07:07:00', 'G07', 'đổi', 'V103')]

if __name__ == '__main__':
    merged, dropped = merge_logs(A, B)
    print('Thứ tự: ' + ', '.join(r[1] for r in merged) + f' | bỏ {dropped}')
    print('\n'.join(report(A, B)))
    print(report([], []))
