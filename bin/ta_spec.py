"""API description of this add-on, read by ta_core."""
ADDON = "TA-canva_for_splunk"
ROOT = "ta_canva_for_splunk"
STREAMS = {'canva_s3': {'sourcetype': 'canva:audit',
              's3_endpoint': '',
              'spec': {'handler': 's3', 'format': 'auto', 'time': 'timestamp'}}}
