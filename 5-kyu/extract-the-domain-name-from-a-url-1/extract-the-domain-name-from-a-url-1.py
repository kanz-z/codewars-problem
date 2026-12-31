from urllib.parse import urlparse
def domain_name(url):
    chunk = list(urlparse(url))
    domain = chunk[1] if chunk[1] != '' else chunk[2]
    domain = domain.replace("www.", '')
    return domain.split('.')[0]