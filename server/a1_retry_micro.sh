#!/bin/bash
# Runs ON THE MICRO SERVER (systemd vijaynews-a1-retry), 24x7, until Oracle has free Ampere A1 capacity in Hyderabad.
# Vijay, 29 Nov 12:00: "Retry from micro server" – Cloud Shell stops every time Oracle signs him out.
# Creates the ALWAYS FREE "vijay-news-a1" (VM.Standard.A1.Flex 4 OCPU / 24 GB, Ubuntu 24.04 ARM, 50 GB) – ₹0, no upgrade.
# Needs ~/.oci/config (API key made once from Cloud Shell) and ~/.ssh/vn_micro.pub. Log: ~/a1.log. Result: ~/A1_IP
set -u
export PATH="$HOME/oci-venv/bin:$PATH" SUPPRESS_LABEL_WARNING=True
C=$(awk -F= '/^tenancy/{print $2}' ~/.oci/config | tr -d ' '); NAME=vijay-news-a1
log() { echo "$(date '+%F %H:%M') $*" >> ~/a1.log; }
[ -s ~/A1_IP ] && { log "A1 already created: $(cat ~/A1_IP)"; sleep 86400; exit 0; }
EXIST=$(oci compute instance list -c "$C" --display-name "$NAME" --lifecycle-state RUNNING --query 'data[0].id' --raw-output 2>/dev/null || true)
if [ -z "$EXIST" ] || [ "$EXIST" = "null" ]; then
  SUB=$(oci network subnet list -c "$C" --query 'data[?"prohibit-public-ip-on-vnic"==`false`] | [0].id' --raw-output)
  IMG=$(oci compute image list -c "$C" --operating-system "Canonical Ubuntu" --operating-system-version "24.04" \
        --shape VM.Standard.A1.Flex --sort-by TIMECREATED --sort-order DESC --query 'data[0].id' --raw-output)
  AD=$(oci iam availability-domain list -c "$C" --query 'data[0].name' --raw-output)
  cat > ~/vn_cloudinit_a1.sh <<'CI'
#!/bin/bash
for i in 1 2 3 4 5; do sudo -u ubuntu git clone --depth 1 https://github.com/jpjaytheertha-hash/vijay-news-server /home/ubuntu/vijay-news-server && break; sleep 20; done
apt-get update -qq && apt-get install -y -qq ffmpeg jq fonts-dejavu-core > /var/log/vn_a1_apt.log 2>&1
echo done > /home/ubuntu/A1_READY
CI
  n=0
  while :; do
    n=$((n+1))
    # Vijay 29 Nov 16:58 "optimise": the account has nothing to delete (1 server, 47 GB) – the limit is Oracle's
    # host capacity, so alternate the full 4-core size with a smaller 2-core one, which fits into far more hosts.
    if [ $((n % 2)) -eq 1 ]; then SC='{"ocpus":4,"memoryInGBs":24}'; else SC='{"ocpus":2,"memoryInGBs":12}'; fi
    if oci compute instance launch -c "$C" --availability-domain "$AD" --shape VM.Standard.A1.Flex \
         --shape-config "$SC" --boot-volume-size-in-gbs 50 --image-id "$IMG" \
         --subnet-id "$SUB" --assign-public-ip true --display-name "$NAME" --ssh-authorized-keys-file ~/.ssh/vn_micro.pub \
         --user-data-file ~/vn_cloudinit_a1.sh --wait-for-state RUNNING --query 'data.id' --raw-output > ~/vn_a1_id.txt 2> ~/vn_a1_err.txt; then
      EXIST=$(tail -1 ~/vn_a1_id.txt); break; fi
    if grep -qi "LimitExceeded\|quota" ~/vn_a1_err.txt; then log "A1 free limit reached – stopping: $(head -c 300 ~/vn_a1_err.txt)"; sleep 86400; exit 1; fi
    [ $((n % 20)) -eq 1 ] && log "try $n ($SC): $(grep -o '"code": "[A-Za-z]*"\|[Oo]ut of host capacity' ~/vn_a1_err.txt | head -1)"
    sleep 120
  done
fi
IP=$(oci compute instance list-vnics --instance-id "$EXIST" --query 'data[0]."public-ip"' --raw-output)
echo "$IP" > ~/A1_IP; log "A1 SERVER READY: $NAME IP=$IP"
