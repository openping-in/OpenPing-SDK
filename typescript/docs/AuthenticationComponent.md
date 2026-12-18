
# AuthenticationComponent

Meta generates authentication text; businesses supply OTP delivery options and optional fixed-copy flags.

## Properties

Name | Type
------------ | -------------
`otpType` | string
`buttonText` | string
`autofillText` | string
`addSecurityRecommendation` | boolean
`codeExpirationMinutes` | number
`supportedApps` | [Array&lt;SupportedApp&gt;](SupportedApp.md)
`zeroTapTermsAccepted` | boolean

## Example

```typescript
import type { AuthenticationComponent } from '@openping/sdk'

// TODO: Update the object below with actual values
const example = {
  "otpType": null,
  "buttonText": null,
  "autofillText": null,
  "addSecurityRecommendation": null,
  "codeExpirationMinutes": null,
  "supportedApps": null,
  "zeroTapTermsAccepted": null,
} satisfies AuthenticationComponent

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as AuthenticationComponent
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


