
# ConnectionRequest


## Properties

Name | Type
------------ | -------------
`wabaId` | string
`phoneNumberId` | string
`accessToken` | string
`appSecret` | string
`webhookVerifyToken` | string

## Example

```typescript
import type { ConnectionRequest } from '@openping/sdk'

// TODO: Update the object below with actual values
const example = {
  "wabaId": null,
  "phoneNumberId": null,
  "accessToken": null,
  "appSecret": null,
  "webhookVerifyToken": null,
} satisfies ConnectionRequest

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as ConnectionRequest
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


