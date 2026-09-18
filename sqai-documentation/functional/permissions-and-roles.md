# Permissions & Roles

This document covers role-based access control for both the Business Configuration UI and the API layer.

---

## 1. Business Configuration UI Roles

The Business Configuration UI at `https://{env}.svevrsclsd001.everesst.kubeport.cegeka.com/business-configuration-ui` uses Keycloak for authentication. Roles are mapped from Keycloak to UI capabilities.

### 1.1 Role Definitions

| Role | Credential Source | Username | Password |
|------|------------------|----------|----------|
| `PAYROLL_OFFICER` | `business-configuration/credentials.yaml` | `payroll_officer` | `payroll_officer` |
| `OPERATOR` | `business-configuration/credentials.yaml` | `operator` | `operator` |
| `BUSINESS_ANALYST` | `business-configuration/credentials.yaml` | `business_analyst` | `operator` |
| `CONFIGURATOR` | `business-configuration/credentials.yaml` | `configurator` | `operator` |
| `dev` (dev1) | `login.resource` (`Login as dev`) | `dev1` | `dev1` |

### 1.2 Feature Access Matrix

The following matrix is derived from the test assertions across all UI test files:

| Feature | PAYROLL_OFFICER | OPERATOR | CONFIGURATOR | BUSINESS_ANALYST | dev (dev1) |
|---------|:-:|:-:|:-:|:-:|:-:|
| **Looncodekaart (Wage Code Card)** | | | | | |
| View wage code card | ✓ | ✓ | ✓ | ✗ | ✓ |
| Edit wage code description | ✗ | ✓ | ✗ | ✗ | ✓ |
| **Loonbegrip (Wage Concepts)** | | | | | |
| View wage concepts | ✓ | ✓ | ✓ | ✗ | ✓ |
| Deviate wage concepts (Afwijken) | ✗ | ✓ | ✓ | ✗ | ✓ |
| Deviate Transportvergoeding | ✗ | ✓ | ✓ | ✗ | ✓ |
| Deviate Eindejaarspremie | ✗ | ✗ | ✗ | ✗ | ✓ |
| Deviate Sectorale premie | ✗ | ✗ | ✗ | ✗ | ✓ |
| Deviate Vakantiegeld | ✗ | ✗ | ✗ | ✗ | ✓ |
| Deviate Maaltijdcheque | ✗ | ✗ | ✗ | ✗ | ✓ |
| Deviate Onkosten | ✗ | ✗ | ✗ | ✗ | ✓ |
| **Referentietabellen** | | | | | |
| View reference tables | ✓ | ✓ | ✓ | ✗ | ✓ |
| **Download** | | | | | |
| Download wage concept configurations | ✓ | ✓ | ✓ | ✗ | ✓ |
| **EcoCheque configuration** | | | | | |
| Change EcoCheque settings | ✗ | ✗ | ✓ | ✗ | ✓ |

### 1.3 Access Denied Behavior

When `BUSINESS_ANALYST` tries to access restricted features:
- **Trigger:** Navigate to Looncodekaart (or any restricted area)
- **Result:** The element `[data-testid="not-authorized-title"]` is displayed
- **Test assertion:** `Wait For Elements State [data-testid="not-authorized-title"] visible`

Source: `business-configuration/business_analyst.robot`, test case `C_7801`

### 1.4 Role Test Coverage

| Role | Test File | Test Case ID(s) |
|------|-----------|-----------------|
| BUSINESS_ANALYST — denied wage concepts | `business_analyst.robot` | `C_7801` |
| PAYROLL_OFFICER — view only wage code card | `wagecodecard.robot` | `C_7792`, `C_7789` |
| OPERATOR — view + edit wage code card | `wagecodecard.robot` | `C_7794`, `C_7791` |
| CONFIGURATOR — view only wage code card | `wagecodecard.robot` | `C_7793`, `C_7790` |
| dev — edit wage code card | `wagecodecard.robot` | `C_11091` |
| PAYROLL_OFFICER — view wage concept | `wageconcepts.robot` | `C_7798` |
| OPERATOR — view + change wage concept | `wageconcepts.robot` | `C_7800`, `C_7788` |
| CONFIGURATOR — view + change wage concept | `wageconcepts.robot` | `C_7799`, `C_7787` |
| PAYROLL_OFFICER — cannot change wage concept | `wageconcepts.robot` | `C_7786` |
| PAYROLL_OFFICER — view referentietabel | `referentietabel.robot` | `C_7795` |
| CONFIGURATOR — view referentietabel | `referentietabel.robot` | `C_7796` |
| OPERATOR — view referentietabel | `referentietabel.robot` | `C_7797` |
| CONFIGURATOR — download | `download.robot` | `C_11084` |
| PAYROLL_OFFICER — download | `download.robot` | `C_11085` |
| OPERATOR — download | `download.robot` | `C_11086` |

---

## 2. API-Level Authentication & Authorization

### 2.1 OAuth2 Flow

The automation suite uses OAuth2 Resource Owner Password Grant (ROPC) for API access:

```
POST {TOKEN_URL}
Content-Type: application/x-www-form-urlencoded

grant_type=password
&client_id={OAUTH_CLIENT_ID}
&client_secret={OAUTH_CLIENT_SECRET}
&username={OAUTH_USERNAME}
&password={OAUTH_PASSWORD}
```

The `AuthManager` in `resources/api/auth.py`:
- Caches the access token until it expires
- Automatically refreshes when the token is near expiry
- Uses an `asyncio.Lock` to prevent concurrent token refresh calls
- All API requests carry `Authorization: Bearer <token>` header

### 2.2 Keycloak SSO for UI

The Business Configuration UI uses the same Keycloak instance (at `{TOKEN_URL}`) for SSO. The UI uses Keycloak's browser-based login flow (not ROPC).

### 2.3 Correlation ID

A unique UUID correlation ID is generated per test session and passed as the `ess_correlation_id` header. This allows tracing all API calls in a single test run through the backend services.

```python
# From tests/__init__.robot and business-configuration/__init__.robot
${uuid}=    Evaluate    uuid.uuid4()    modules=uuid
Set Global Variable  ${correlation_id}  ${uuid}
${client} =   Init Client    env=${ENV}    use_mock=False   ess_correlation_id=${correlation_id}
```

### 2.4 API Authorization Boundaries

The automation suite uses a single service account with broad API access. The suite is not designed to test API-level authorization (that is handled by the UI role tests). All API calls in the test suite succeed unless:

1. The request body fails server-side validation (produces validation error responses)
2. The resource does not exist (404)
3. The operation is not allowed in the current state (409 conflict)

---

## 3. Pulsar Messaging Authentication

### 3.1 TLS Certificate Authentication

The Pulsar client uses mutual TLS authentication:

| Certificate File | Path | Purpose |
|------------------|------|---------|
| CA Certificate | `resources/api/pulsar/ca.cert.pem` | Trust anchor |
| Full CA Chain | `resources/api/pulsar/ca.cert_full.pem` | Extended chain |
| Client Certificate | `resources/api/pulsar/my-role.cert.pem` | Client identity |
| Client Private Key | `resources/api/pulsar/my-role.key-pk8.pem` | Client private key (PKCS8 format) |

**Pulsar URL:** `pulsar+ssl://pulsar-tst02-sni.everesst.cegeka.com:443`

The role (`my-role`) determines which topics the client can subscribe to.

---

## 4. TestRail Access

TestRail integration uses HTTP Basic Authentication:

| Config Key | Env Variable | Description |
|-----------|-------------|-------------|
| `testrail_url` | `TESTRAIL_URL` | TestRail instance base URL |
| `testrail_user` | `TESTRAIL_USER` | TestRail username (email) |
| `testrail_api` | `TESTRAIL_API_TOKEN` | TestRail API token (used as password) |

Source: `resources/api/testrailAPI.py`, `TestRailAPI.__send_request()` uses `httpx.BasicAuth(username, api_key)`.

---

## 5. Route Guards and Access Control Implementation

### 5.1 UI Route Guard Implementation

The Business Configuration UI's route guards are implemented server-side by Keycloak roles. The frontend reads Keycloak JWT claims to determine feature visibility.

The tests verify the resulting UI behavior rather than the guard implementation:

**For denied access:**
```robot
Wait For Elements State    [data-testid="not-authorized-title"]    visible
```

**For missing edit button:**
```robot
${visible}=    Run Keyword And Return Status
...    Wait For Elements State    [data-testid="submit-update-deviate-button"]    visible    timeout=3s
Should Be Equal    ${visible}    ${FALSE}
```

**For disabled button:**
```robot
${visible}=    Run Keyword And Return Status
...    Wait For Elements State    [data-testid="wage-concept-edit-deviate-button"]    disabled    timeout=5s
Should Be True    ${visible}
```

### 5.2 Feature Visibility Patterns

Three distinct UI patterns are used for access control:

| Pattern | When Used | Test Assertion |
|---------|-----------|----------------|
| Page-level denial (`not-authorized-title`) | Role has no access to the page | `Wait For Elements State visible` |
| Element not rendered | Role lacks the feature but has page access | `Run Keyword And Return Status ... visible` → `${FALSE}` |
| Element rendered but disabled | Role can see but not use the feature | `Wait For Elements State disabled` |

---

## 6. Mock Client (Test-Only)

For unit-level testing without a live server, a `MockAsyncClient` is available in `resources/api/mock_client.py`:

```python
MockAsyncClient.add_response(
    method: str,           # HTTP method
    url_pattern: str,      # Glob pattern (* wildcards)
    status: int,           # Response status code
    body: dict,            # Response body
    headers: dict          # Response headers
)
```

The mock client is activated by passing `use_mock=True` to `init_client()`. It is not used in the current production test suite (all tests use `use_mock=False`), but is available for isolated development.
