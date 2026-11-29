#!/bin/bash
# Run ONCE in Oracle Cloud Shell (Vijay signed in). Gives the micro server its own Oracle API key (₹0) and starts
# the 24x7 A1 retry service there (server/a1_retry_micro.sh). Vijay, 29 Nov 12:00: "Retry from micro server".
set -eu
M=ubuntu@129.225.114.117; S="ssh -o ConnectTimeout=20 -i $HOME/.ssh/vn_micro $M"
U="${OCI_CS_USER_OCID:?run in Oracle Cloud Shell}"; T="${OCI_TENANCY:?}"
echo "1/4 installing the Oracle CLI on the micro server (2-4 min)…"
$S 'cd ~/vijay-news-server && git pull -q; sudo apt-get install -y -qq python3-venv >/dev/null 2>&1; [ -x ~/oci-venv/bin/oci ] || { python3 -m venv ~/oci-venv && ~/oci-venv/bin/pip install -q oci-cli; }
    mkdir -p ~/.oci && chmod 700 ~/.oci; [ -f ~/.oci/key.pem ] || { openssl genrsa -out ~/.oci/key.pem 2048 2>/dev/null; chmod 600 ~/.oci/key.pem; }
    openssl rsa -pubout -in ~/.oci/key.pem 2>/dev/null' > ~/vn_micro_oci_pub.pem
echo "2/4 registering the micro server's key with your Oracle user…"
# Cloud Shell's openssl is FIPS-only (no MD5) – the fingerprint is computed on the micro server
FP=$($S 'openssl rsa -pubin -in <(openssl rsa -pubout -in ~/.oci/key.pem 2>/dev/null) -outform DER 2>/dev/null | openssl md5 -c | sed "s/.*= //"')
case "$FP" in ??:??:*) ;; *) echo "could not compute the key fingerprint: '$FP'"; exit 1;; esac
echo "   fingerprint $FP"
oci iam user api-key list --user-id "$U" --all --query 'data[]."fingerprint"' --raw-output | grep -qF "$FP" || \
  oci iam user api-key upload --user-id "$U" --key-file ~/vn_micro_oci_pub.pem > /dev/null
echo "3/4 writing the micro server's Oracle config…"
$S "printf '[DEFAULT]\nuser=$U\nfingerprint=$FP\ntenancy=$T\nregion=ap-hyderabad-1\nkey_file=/home/ubuntu/.oci/key.pem\n' > ~/.oci/config; chmod 600 ~/.oci/config"
scp -q -i ~/.ssh/vn_micro ~/.ssh/vn_micro.pub "$M":.ssh/vn_micro.pub
sleep 20   # a new API key takes a few seconds to become active
$S '~/oci-venv/bin/oci iam region list --query "data[0].name" --raw-output' >/dev/null && echo "   key works"
echo "4/4 starting the 24x7 A1 retry service…"
$S 'rm -f ~/a1.log; sudo tee /etc/systemd/system/vijaynews-a1-retry.service >/dev/null <<EOF
[Unit]
Description=Vijay News – keep trying to create the free Ampere A1 server
After=network-online.target
[Service]
User=ubuntu
ExecStart=/bin/bash /home/ubuntu/vijay-news-server/server/a1_retry_micro.sh
Restart=always
RestartSec=60
Nice=10
[Install]
WantedBy=multi-user.target
EOF
sudo systemctl daemon-reload && sudo systemctl enable vijaynews-a1-retry && sudo systemctl restart vijaynews-a1-retry && sleep 30 && tail -3 ~/a1.log; systemctl is-active vijaynews-a1-retry'
echo "DONE – the micro server now retries A1 every 3 minutes, 24x7 (log: ~/a1.log on the micro server)."
