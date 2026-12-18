
# BroadcastCreate


## Properties

Name | Type
------------ | -------------
`variables` | { [key: string]: any; }
`name` | string
`templateId` | string
`uploadId` | string
`uploadIds` | Array&lt;string | null&gt;
`contactIds` | Array&lt;string | null&gt;
`scheduledAt` | Date
`onLimit` | string
`retryHeldBack` | boolean

## Example

```typescript
import type { BroadcastCreate } from '@openping/sdk'

// TODO: Update the object below with actual values
const example = {
  "variables": null,
  "name": null,
  "templateId": null,
  "uploadId": null,
  "uploadIds": null,
  "contactIds": null,
  "scheduledAt": null,
  "onLimit": null,
  "retryHeldBack": null,
} satisfies BroadcastCreate

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as BroadcastCreate
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


