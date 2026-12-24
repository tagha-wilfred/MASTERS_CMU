# Security

## Intended use

This repository is an educational, local demonstration of TCP framing,
asynchronous event handling, and basic client-server architecture. It is not a
production chat service and is not affiliated with or configured to access any
university system.

The public JSON-lines protocol was created specifically for this portfolio. It
does not contain classroom endpoints, credentials, identifiers, packet
captures, private addressing, or the classroom command protocol.

## Safe defaults

- The server binds to `127.0.0.1` by default.
- The client rejects non-loopback destinations by default.
- A non-loopback host requires the explicit `--allow-remote` option.
- The repository contains no secrets or required environment variables.
- GitHub Actions receives read-only repository-content permission.

## Limitations

The demo does not provide authentication, authorization, encryption,
persistent storage, abuse prevention, or production-grade audit logging. Do
not expose it to an untrusted network, use real credentials, or transmit
sensitive information through it. The `--allow-remote` option exists only for
deliberate experimentation on a trusted, isolated network.

## Reporting a problem

If you discover a security issue, do not include credentials, private network
details, or personal data in a public issue. Contact the repository owner
privately through the contact method shown on their GitHub profile.

