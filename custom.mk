# Copyright (c) 2026 FLEXT Team. All rights reserved.
# SPDX-License-Identifier: MIT

_custom-check:
	+@status=0; \
	$(SELF_MAKE) _builtin-check || status=$$?; \
	for receipt in "$(PROJECT_ROOT)"/.reports/gates/*/check/*/*/*.raw.log; do \
		[ -f "$$receipt" ] || continue; \
		printf '\nNative check receipt: %s\n' "$$receipt"; \
		cat "$$receipt" || { \
			receipt_status=$$?; \
			[ "$$status" -ne 0 ] || status=$$receipt_status; \
		}; \
	done; \
	exit "$$status"
