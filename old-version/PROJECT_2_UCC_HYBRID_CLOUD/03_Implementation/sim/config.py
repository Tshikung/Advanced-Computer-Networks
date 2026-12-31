"""Design parameters. These are YOUR design decisions: set them, then justify each in the report."""
SPINES = 2            # number of spine switches
LEAVES = 4            # number of leaf (top-of-rack) switches
SERVERS_PER_LEAF = 4
LEAF_SPINE_GBPS = 40  # uplink capacity per leaf-spine link
SERVER_LEAF_GBPS = 10
BORDER_LEAVES = 2     # leaves that connect to firewall / cloud gateway
CLOUD_LINK_GBPS = 10  # dedicated link / VPN capacity to public cloud

# Traffic assumptions (state in report)
EAST_WEST_RATIO = 0.7        # share of traffic staying inside the DC
PEAK_USERS = 50_000
MBPS_PER_USER_NS = 0.5       # average north-south Mbps per concurrent user

# Growth model
ANNUAL_USER_GROWTH = 0.30
ANNUAL_STORAGE_GROWTH = 0.40
STORAGE_START_TB = 200
YEARS = 5
