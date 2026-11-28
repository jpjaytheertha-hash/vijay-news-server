#!/bin/bash
# Run in Oracle Cloud Shell. Creates the ALWAYS FREE Ampere A1 server "vijay-news-a1" (VM.Standard.A1.Flex,
# 4 OCPU / 24 GB, Ubuntu 24.04 ARM, 50 GB boot) – inside Oracle's Always Free allowance, ₹0, no upgrade.
# Why: a live ticking clock on the stream needs re-encoding, which the E2.1.Micro cannot do (Vijay, 29 Nov).
# Hyderabad is often "Out of host capacity" for A1 – this keeps retrying (every 60 s, up to TRIES times).
set -u
C="${OCI_TENANCY:?run this in Oracle Cloud Shell}"; NAME=vijay-news-a1; TRIES="${TRIES:-90}"
EXIST=$(oci compute instance list -c "$C" --display-name "$NAME" --lifecycle-state RUNNING --query 'data[0].id' --raw-output 2>/dev/null || true)
if [ -n "$EXIST" ] && [ "$EXIST" != "null" ]; then echo "already exists: $EXIST"; else
  SUB=$(oci network subnet list -c "$C" --query 'data[?"prohibit-public-ip-on-vnic"==`false`] | [0].id' --raw-output)
  IMG=$(oci compute image list -c "$C" --operating-system "Canonical Ubuntu" --operating-system-version "24.04" \
        --shape VM.Standard.A1.Flex --sort-by TIMECREATED --sort-order DESC --query 'data[0].id' --raw-output)
  [ -f ~/.ssh/vn_micro ] || ssh-keygen -t rsa -b 4096 -N "" -f ~/.ssh/vn_micro -q
  cat > ~/vn_cloudinit_a1.sh <<'CI'
#!/bin/bash
for i in 1 2 3 4 5; do sudo -u ubuntu git clone --depth 1 https://github.com/jpjaytheertha-hash/vijay-news-server /home/ubuntu/vijay-news-server && break; sleep 20; done
apt-get update -qq && apt-get install -y -qq ffmpeg jq fonts-dejavu-core > /var/log/vn_a1_apt.log 2>&1
echo done > /home/ubuntu/A1_READY
CI
  ADS=$(oci iam availability-domain list -c "$C" --query 'data[].name' --raw-output | tr -d '[]", ' | grep -v '^$')
  for try in $(seq 1 "$TRIES"); do
    for AD in $ADS; do
      if oci compute instance launch -c "$C" --availability-domain "$AD" --shape VM.Standard.A1.Flex \
           --shape-config '{"ocpus":4,"memoryInGBs":24}' --boot-volume-size-in-gbs 50 --image-id "$IMG" \
           --subnet-id "$SUB" --assign-public-ip true --display-name "$NAME" --ssh-authorized-keys-file ~/.ssh/vn_micro.pub \
           --user-data-file ~/vn_cloudinit_a1.sh --wait-for-state RUNNING --query 'data.id' --raw-output > ~/vn_a1_id.txt 2> ~/vn_a1_err.txt; then
        EXIST=$(tail -1 ~/vn_a1_id.txt); break 2; fi
      if grep -qi "capacity\|TooManyRequests\|InternalError\|ServiceUnavailable" ~/vn_a1_err.txt; then echo "$(date +%H:%M) $AD busy: $(grep -o '"code": "[A-Za-z]*"\|capacity' ~/vn_a1_err.txt | head -1) (try $try/$TRIES)"; continue; fi
      if grep -qi "LimitExceeded\|quota" ~/vn_a1_err.txt; then echo "A1 free limit reached:"; cat ~/vn_a1_err.txt; exit 1; fi
      cat ~/vn_a1_err.txt; exit 1
    done
    sleep 120
  done
  [ -n "${EXIST:-}" ] || { echo "no A1 capacity after $TRIES tries – run again later"; exit 2; }
fi
IP=$(oci compute instance list-vnics --instance-id "$EXIST" --query 'data[0]."public-ip"' --raw-output)
echo "A1 SERVER READY: $NAME  IP=$IP"; echo "$IP" > ~/vn_a1_ip.txt
