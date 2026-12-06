"""Shared signed communications-window contract. Adapters supply trusted targets.

This validates scope, not signatures. A live signature/revocation verifier and
atomic operation ledger are mandatory at each adapter's execution boundary.
Desktop subject checks are local UID/workspace checks, not an off-host identity.
"""
from datetime import datetime, timedelta, timezone
from pathlib import Path

class Denied(RuntimeError):
    pass

SCHEMA = 'briar-comms-window-v1'

def parse_time(value):
    try:
        return datetime.strptime(value, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=timezone.utc)
    except (TypeError, ValueError) as exc:
        raise Denied('invalid grant time') from exc

def validate_contract(grant, resource, now, *, executor, source_hash, dependencies,
                      verifier, uid, cwd):
    authority = grant.get('authority', {})
    bindings = grant.get('bindings', {})
    if not isinstance(authority, dict) or not isinstance(bindings, dict):
        raise Denied('invalid grant contract')
    workspace = bindings.get('workspace')
    if not isinstance(workspace, str) or not Path(workspace).is_absolute():
        raise Denied('invalid workspace binding')
    expected = {'resource': resource, 'subject': 'current Codex root agent',
                'unix_uid': uid, 'workspace': workspace, 'executor': executor,
                'executor_sha256': source_hash, 'dependencies': dependencies}
    if grant.get('schema') != SCHEMA or bindings != expected:
        raise Denied('grant subject, resource or frozen executor mismatch')
    if cwd.resolve() != Path(workspace).resolve():
        raise Denied('wrong workspace')
    if authority.get('signature_namespace') != SCHEMA or authority.get('verifier_identity') != verifier:
        raise Denied('wrong authority verifier')
    if authority.get('non_transferable') is not True or authority.get('non_delegable') is not True:
        raise Denied('grant is transferable or delegable')
    issued = parse_time(authority.get('issued_at'))
    expiry = parse_time(authority.get('expires_at'))
    if not issued <= now < expiry or not timedelta(0) < expiry-issued <= timedelta(hours=24):
        raise Denied('grant expired, premature or exceeds 24 hours')
    nonce = authority.get('nonce')
    if not isinstance(nonce, str) or not nonce or len(nonce) > 128 or any(c not in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_' for c in nonce):
        raise Denied('invalid grant nonce')
    return expiry, nonce
