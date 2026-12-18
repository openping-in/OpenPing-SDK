
# SignupRequest


## Properties

Name | Type
------------ | -------------
`firstName` | string
`lastName` | string
`phone` | [PhoneNumber](PhoneNumber.md)
`orgName` | string
`address` | [Address](Address.md)
`orgWebsite` | string
`email` | string
`password` | string

## Example

```typescript
import type { SignupRequest } from '@openping/sdk'

// TODO: Update the object below with actual values
const example = {
  "firstName": null,
  "lastName": null,
  "phone": null,
  "orgName": null,
  "address": null,
  "orgWebsite": null,
  "email": null,
  "password": null,
} satisfies SignupRequest

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as SignupRequest
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


