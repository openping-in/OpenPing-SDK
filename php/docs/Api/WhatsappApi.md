# OpenPing\WhatsappApi



All URIs are relative to http://localhost, except if the operation defines another base path.

| Method | HTTP request | Description |
| ------------- | ------------- | ------------- |
| [**deleteConnection()**](WhatsappApi.md#deleteConnection) | **DELETE** /whatsapp/connection | Delete Connection |
| [**embeddedSignup()**](WhatsappApi.md#embeddedSignup) | **POST** /whatsapp/embedded-signup | Embedded Signup |
| [**getConnection()**](WhatsappApi.md#getConnection) | **GET** /whatsapp/connection | Get Connection |
| [**putConnection()**](WhatsappApi.md#putConnection) | **PUT** /whatsapp/connection | Put Connection |


## `deleteConnection()`

```php
deleteConnection(): mixed
```

Delete Connection

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer authorization: PersonalAccessToken
$config = OpenPing\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new OpenPing\Api\WhatsappApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);

try {
    $result = $apiInstance->deleteConnection();
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling WhatsappApi->deleteConnection: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

This endpoint does not need any parameter.

### Return type

**mixed**

### Authorization

[PersonalAccessToken](../../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `embeddedSignup()`

```php
embeddedSignup($embedded_signup_request): mixed
```

Embedded Signup

Finish Meta's Embedded Signup: the browser sends the pop-up's code and IDs.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer authorization: PersonalAccessToken
$config = OpenPing\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new OpenPing\Api\WhatsappApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$embedded_signup_request = new \OpenPing\Model\EmbeddedSignupRequest(); // \OpenPing\Model\EmbeddedSignupRequest

try {
    $result = $apiInstance->embeddedSignup($embedded_signup_request);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling WhatsappApi->embeddedSignup: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **embedded_signup_request** | [**\OpenPing\Model\EmbeddedSignupRequest**](../Model/EmbeddedSignupRequest.md)|  | |

### Return type

**mixed**

### Authorization

[PersonalAccessToken](../../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `getConnection()`

```php
getConnection(): mixed
```

Get Connection

Connection status. Any signed-in user may ask — the dashboard gate does — but webhook details only go to someone who can manage it.

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer authorization: PersonalAccessToken
$config = OpenPing\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new OpenPing\Api\WhatsappApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);

try {
    $result = $apiInstance->getConnection();
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling WhatsappApi->getConnection: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

This endpoint does not need any parameter.

### Return type

**mixed**

### Authorization

[PersonalAccessToken](../../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)

## `putConnection()`

```php
putConnection($connection_request): mixed
```

Put Connection

### Example

```php
<?php
require_once(__DIR__ . '/vendor/autoload.php');


// Configure Bearer authorization: PersonalAccessToken
$config = OpenPing\Configuration::getDefaultConfiguration()->setAccessToken('YOUR_ACCESS_TOKEN');


$apiInstance = new OpenPing\Api\WhatsappApi(
    // If you want use custom http client, pass your client which implements `GuzzleHttp\ClientInterface`.
    // This is optional, `GuzzleHttp\Client` will be used as default.
    new GuzzleHttp\Client(),
    $config
);
$connection_request = new \OpenPing\Model\ConnectionRequest(); // \OpenPing\Model\ConnectionRequest

try {
    $result = $apiInstance->putConnection($connection_request);
    print_r($result);
} catch (Exception $e) {
    echo 'Exception when calling WhatsappApi->putConnection: ', $e->getMessage(), PHP_EOL;
}
```

### Parameters

| Name | Type | Description  | Notes |
| ------------- | ------------- | ------------- | ------------- |
| **connection_request** | [**\OpenPing\Model\ConnectionRequest**](../Model/ConnectionRequest.md)|  | |

### Return type

**mixed**

### Authorization

[PersonalAccessToken](../../README.md#PersonalAccessToken)

### HTTP request headers

- **Content-Type**: `application/json`
- **Accept**: `application/json`

[[Back to top]](#) [[Back to API list]](../../README.md#endpoints)
[[Back to Model list]](../../README.md#models)
[[Back to README]](../../README.md)
