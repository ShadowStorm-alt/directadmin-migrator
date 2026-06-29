# DirectAdmin Migrator

A production-grade migration orchestrator for migrating hosting accounts from **cPanel → DirectAdmin** using a **staging-based, queue-driven, disk-aware pipeline**.

This tool is designed for large-scale migrations (1000+ accounts) in constrained hosting environments where both source and destination servers have limited disk space.

---

# ⚠️ WARNING

This tool performs live production migrations.

It will:
- Create and delete backups on production servers
- Transfer and restore hosting accounts
- Modify user ownership, reseller structures, DNS, mail, and databases

**Do not run on production environments without testing.**

---

# 🎯 Purpose

DirectAdmin Migrator solves the key challenges in large-scale cPanel → DirectAdmin migrations:

- Limited disk space on cPanel servers
- Limited disk space on DirectAdmin servers
- Need for reseller ownership preservation
- Need for safe retries and resume capability
- Need for structured, auditable migrations
- Need to avoid full-server staging duplication

---

# 🧠 Architecture Overview

The system uses a **staging orchestrator model**:

```
cPanel Servers -> Staging Server -> DirectAdmin Servers
```

---

# 🔁 Migration Flow

PENDING -> BACKUP -> TRANSFER -> RESTORE -> VALIDATE -> DONE

---

# 📁 Project Structure

directadmin-migrator/
- src/
- docs/
- scripts/
- data/
- logs/

---

# 🚀 Quick Start

git clone repo
cd directadmin-migrator
bash scripts/install.sh
python3 src/main.py worker

---

# ⚙️ Configuration

Stored in config.yaml

cpanel:
  ssh_user: root
  pkgacct_path: /scripts/pkgacct

staging:
  path: /migration

directadmin:
  host: da.example.com

workers:
  max_threads: 3

---

# 🧠 Disk Safety Model

Required Space = Account Size × Safety Factor

cPanel: 1.0x
Staging: 1.2x
DirectAdmin: 1.5x

---

# 👥 Reseller Mapping

cPanel Reseller -> DirectAdmin Reseller preserved via mapping layer

---

# 🔄 Worker System

Multiple workers process queue safely with locking

---

# 🧪 Validation

- HTTP check
- DB check
- Mail check
- SSL check

---

# 🧯 Failure Handling

Retry system with max attempts before marking FAILED

---

# 📌 Roadmap

- Queue engine
- Worker system
- Migration automation
- Reseller mapping
- Dashboard

---
