# Gate 0: capture and provenance checks

## Result

PASS. Tests used the local HTTP fixture server. The capture implementation was also hardened after a real state homepage contained an anchor without an `href` value and triggered an exception; missing attributes now produce an empty link URL and the parser test passes.

## Six required checks

1. PASS — `/cdn-header` returns HTTP 200 with Cloudflare and Akamai response headers and is captured. Test: `test_cdn_headers_do_not_block_normal_page`.
2. PASS — `/challenge-word` contains the phrase “challenge an assessment” and is captured. Test: `test_generic_challenge_word_does_not_block_normal_page`.
3. PASS — a div-only page falls back to body extraction and records its link and h2 level. Test: `test_div_layout_falls_back_and_extracts_h2`.
4. PASS — a windows-1252 page title decodes as `Café Services`. Test: `test_windows_1252_meta_charset_decodes_title`.
5. PASS — a page without links or headings is `no-content`; the validator rejects it as verified evidence. Tests: `test_empty_html_is_no_content` and `test_no_content_capture_cannot_be_verified`.
6. PASS — service items use normalized whole-item equality; fragment tests fail. Verified schema-2 rows require a snapshot, matching SHA-256, and matching reparsed fields. Tests: `test_fragment_service_item_fails_exact_match`, `test_verified_capture_without_snapshot_fails`, `test_verified_capture_snapshot_hash_mismatch_fails`, and `test_verified_capture_snapshot_reparse_mismatch_fails`.

## Test output

```text
Ran 85 tests in 63.729s
OK
```

The full test suite includes the local fixture-server capture tests. The separate `test_missing_href_does_not_crash_parser_or_batch` also passes.

## External reachability measurement

A real capture of `https://www.usa.gov/` returned `captured`, HTTP 200. The captured page title was “Making government services easier to find | USAGov Lock Warning”. The exact capture timestamp is preserved in `evidence/raw/connectivity/20261220T080407-6a00819f.json`.

The client date context is 2026-12-15, while this environment wrote capture timestamps on 2026-12-20 UTC. Those future-dated records are retained as raw observations but must be recaptured locally before their dates are relied upon for routing evidence.

