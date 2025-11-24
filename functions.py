

def identifyIPType(items):
    if not items or not items.strip():
        return {}
    
    #split the ips by comma and add each to an array
    ip_array = [ip.strip() for ip in items.split(',')]
    ip_types = {}
    
    for ip in ip_array:
        if not ip:  #skip empty
            continue
            
        ip_type = checkIPType(ip)
        ip_types[ip] = ip_type
    
    return ip_types


def checkIPType(ip):

    if not ip:
        return 'Invalid'
    if isIPv4(ip):
        return 'IPv4'
    if isIPv6(ip):
        return 'IPv6'
    return 'Invalid'


def isIPv4(ip):
  
    import re
    
    #IPv4 pattern matching
    ipv4_pattern = r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}'
    return bool(re.match(ipv4_pattern, ip))


def isIPv6(ip):
    
    import re
    #IPv6 pattern matching
    ipv6_pattern = (r'\.{1,4}\:\.{1,4}\:\.{1,4}\:\.{1,4}\:\.{1,4}\:\.{1,4}\:\.{1,4}\:\.{1,4}' +  # Eight Groups
                    r'\.{1,4}\:\.{1,4}\:\.{1,4}\:\.{1,4}\:\.{1,4}\:\.{1,4}\:\.{1,4}' +  # Seven Groups
                    r'\.{1,4}\:\.{1,4}\:\.{1,4}\:\.{1,4}\:\.{1,4}\:\.{1,4}' +  # Six Groups
                    r'\.{1,4}\:\.{1,4}\:\.{1,4}\:\.{1,4}\:\.{1,4}' +  # Five Groups
                    r'\.{1,4}\:\.{1,4}\:\.{1,4}\:\.{1,4}' +  # Four Groups
                    r'\.{1,4}\:\.{1,4}\:\.{1,4}' +  # Three Groups
                    r'\.{1,4}\:\.{1,4}')  # Two Groups
    return bool(re.match(ipv6_pattern, ip))

