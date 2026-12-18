# @openping/sdk@0.1.0

A TypeScript SDK client for the localhost API.

## Usage

First, install the SDK from npm.

```bash
npm install @openping/sdk --save
```

Next, try it out.


```ts
import {
  Configuration,
  AuthApi,
} from '@openping/sdk';
import type { MeRequest } from '@openping/sdk';

async function example() {
  console.log("🚀 Testing @openping/sdk SDK...");
  const config = new Configuration({ 
    // Configure HTTP bearer authorization: PersonalAccessToken
    accessToken: "YOUR BEARER TOKEN",
  });
  const api = new AuthApi(config);

  try {
    const data = await api.me();
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```


## Documentation

### API Endpoints

All URIs are relative to *http://localhost*

| Class | Method | HTTP request | Description
| ----- | ------ | ------------ | -------------
*AuthApi* | [**me**](docs/AuthApi.md#me) | **GET** /auth/me | Me
*BroadcastsApi* | [**broadcastReport**](docs/BroadcastsApi.md#broadcastreport) | **GET** /broadcasts/{broadcast_id}/report | Broadcast Report
*BroadcastsApi* | [**cancelBroadcast**](docs/BroadcastsApi.md#cancelbroadcast) | **POST** /broadcasts/{broadcast_id}/cancel | Cancel Broadcast
*BroadcastsApi* | [**createBroadcast**](docs/BroadcastsApi.md#createbroadcast) | **POST** /broadcasts | Create Broadcast
*BroadcastsApi* | [**dailyAllowance**](docs/BroadcastsApi.md#dailyallowance) | **GET** /broadcasts/allowance | Daily Allowance
*BroadcastsApi* | [**exportBroadcast**](docs/BroadcastsApi.md#exportbroadcast) | **GET** /broadcasts/{broadcast_id}/export.csv | Export Broadcast
*BroadcastsApi* | [**getBroadcast**](docs/BroadcastsApi.md#getbroadcast) | **GET** /broadcasts/{broadcast_id} | Get Broadcast
*BroadcastsApi* | [**listBroadcasts**](docs/BroadcastsApi.md#listbroadcasts) | **GET** /broadcasts | List Broadcasts
*BroadcastsApi* | [**listSendableTemplates**](docs/BroadcastsApi.md#listsendabletemplates) | **GET** /broadcasts/templates | List Sendable Templates
*BroadcastsApi* | [**pauseBroadcast**](docs/BroadcastsApi.md#pausebroadcast) | **POST** /broadcasts/{broadcast_id}/pause | Pause Broadcast
*BroadcastsApi* | [**previewBroadcast**](docs/BroadcastsApi.md#previewbroadcast) | **POST** /broadcasts/preview | Preview Broadcast
*BroadcastsApi* | [**retryBroadcast**](docs/BroadcastsApi.md#retrybroadcast) | **POST** /broadcasts/{broadcast_id}/retry | Retry Broadcast
*BroadcastsApi* | [**sendTest**](docs/BroadcastsApi.md#sendtest) | **POST** /broadcasts/test | Send Test
*BroadcastsApi* | [**uploadMedia**](docs/BroadcastsApi.md#uploadmedia) | **POST** /broadcasts/media | Upload Media
*ContactsApi* | [**createContact**](docs/ContactsApi.md#createcontact) | **POST** /contacts | Create Contact
*ContactsApi* | [**createUpload**](docs/ContactsApi.md#createupload) | **POST** /contacts/uploads | Create Upload
*ContactsApi* | [**getUpload**](docs/ContactsApi.md#getupload) | **GET** /contacts/uploads/{upload_id} | Get Upload
*ContactsApi* | [**listContacts**](docs/ContactsApi.md#listcontacts) | **GET** /contacts | List Contacts
*ContactsApi* | [**listUploads**](docs/ContactsApi.md#listuploads) | **GET** /contacts/uploads | List Uploads
*ContactsApi* | [**optInContact**](docs/ContactsApi.md#optincontact) | **DELETE** /contacts/{contact_id}/opt-out | Opt In Contact
*ContactsApi* | [**optOutContact**](docs/ContactsApi.md#optoutcontact) | **PUT** /contacts/{contact_id}/opt-out | Opt Out Contact
*ContactsApi* | [**readHeaders**](docs/ContactsApi.md#readheaders) | **POST** /contacts/uploads/headers | Read Headers
*FlowsApi* | [**catalogProducts**](docs/FlowsApi.md#catalogproducts) | **GET** /flows/meta/catalogs/{catalog_id}/products | Catalog Products
*FlowsApi* | [**catalogs**](docs/FlowsApi.md#catalogs) | **GET** /flows/meta/catalogs | Catalogs
*FlowsApi* | [**checkGraph**](docs/FlowsApi.md#checkgraph) | **POST** /flows/check | Check Graph
*FlowsApi* | [**createFlow**](docs/FlowsApi.md#createflow) | **POST** /flows | Create Flow
*FlowsApi* | [**deleteFlow**](docs/FlowsApi.md#deleteflow) | **DELETE** /flows/{flow_id} | Delete Flow
*FlowsApi* | [**getFlow**](docs/FlowsApi.md#getflow) | **GET** /flows/{flow_id} | Get Flow
*FlowsApi* | [**listFlows**](docs/FlowsApi.md#listflows) | **GET** /flows | List Flows
*FlowsApi* | [**listMedia**](docs/FlowsApi.md#listmedia) | **GET** /flows/media | List Media
*FlowsApi* | [**mediaFile**](docs/FlowsApi.md#mediafile) | **GET** /flows/media/{media_id}/file | Media File
*FlowsApi* | [**nodeCatalog**](docs/FlowsApi.md#nodecatalog) | **GET** /flows/node-catalog | Node Catalog
*FlowsApi* | [**updateFlow**](docs/FlowsApi.md#updateflow) | **PATCH** /flows/{flow_id} | Update Flow
*FlowsApi* | [**uploadFlowMedia**](docs/FlowsApi.md#uploadflowmedia) | **POST** /flows/media | Upload Flow Media
*FlowsApi* | [**whatsappFlows**](docs/FlowsApi.md#whatsappflows) | **GET** /flows/meta/whatsapp-flows | Whatsapp Flows
*InboxApi* | [**conversations**](docs/InboxApi.md#conversations) | **GET** /inbox/conversations | Conversations
*InboxApi* | [**download**](docs/InboxApi.md#download) | **GET** /inbox/media/{asset_id} | Download
*InboxApi* | [**messages**](docs/InboxApi.md#messages) | **GET** /inbox/conversations/{cid}/messages | Messages
*InboxApi* | [**read**](docs/InboxApi.md#read) | **POST** /inbox/conversations/{cid}/read | Read
*InboxApi* | [**retryDownload**](docs/InboxApi.md#retrydownload) | **POST** /inbox/media/{asset_id}/retry | Retry Download
*InboxApi* | [**send**](docs/InboxApi.md#send) | **POST** /inbox/conversations/{cid}/messages | Send
*InboxApi* | [**startConversation**](docs/InboxApi.md#startconversation) | **POST** /inbox/conversations | Start Conversation
*InboxApi* | [**upload**](docs/InboxApi.md#upload) | **POST** /inbox/media | Upload
*TemplatesApi* | [**createTemplate**](docs/TemplatesApi.md#createtemplate) | **POST** /templates | Create Template
*TemplatesApi* | [**deleteTemplate**](docs/TemplatesApi.md#deletetemplate) | **DELETE** /templates/{template_id} | Delete Template
*TemplatesApi* | [**listTemplates**](docs/TemplatesApi.md#listtemplates) | **GET** /templates | List Templates
*TemplatesApi* | [**syncTemplates**](docs/TemplatesApi.md#synctemplates) | **POST** /templates/sync | Sync Templates
*TemplatesApi* | [**updateTemplate**](docs/TemplatesApi.md#updatetemplate) | **PUT** /templates/{template_id} | Update Template
*TemplatesApi* | [**uploadMediaSample**](docs/TemplatesApi.md#uploadmediasample) | **POST** /templates/media | Upload Media Sample
*WhatsappApi* | [**deleteConnection**](docs/WhatsappApi.md#deleteconnection) | **DELETE** /whatsapp/connection | Delete Connection
*WhatsappApi* | [**embeddedSignup**](docs/WhatsappApi.md#embeddedsignupoperation) | **POST** /whatsapp/embedded-signup | Embedded Signup
*WhatsappApi* | [**getConnection**](docs/WhatsappApi.md#getconnection) | **GET** /whatsapp/connection | Get Connection
*WhatsappApi* | [**putConnection**](docs/WhatsappApi.md#putconnection) | **PUT** /whatsapp/connection | Put Connection


### Models

- [Address](docs/Address.md)
- [AuthenticationComponent](docs/AuthenticationComponent.md)
- [BodyComponent](docs/BodyComponent.md)
- [BroadcastCreate](docs/BroadcastCreate.md)
- [BroadcastPreview](docs/BroadcastPreview.md)
- [BroadcastTest](docs/BroadcastTest.md)
- [ButtonsInner](docs/ButtonsInner.md)
- [CarouselCard](docs/CarouselCard.md)
- [ChangePasswordRequest](docs/ChangePasswordRequest.md)
- [ConnectionRequest](docs/ConnectionRequest.md)
- [ContactCreate](docs/ContactCreate.md)
- [CopyCodeButton](docs/CopyCodeButton.md)
- [CreateApiTokenRequest](docs/CreateApiTokenRequest.md)
- [EmbeddedSignupRequest](docs/EmbeddedSignupRequest.md)
- [FlowButton](docs/FlowButton.md)
- [FlowEdge](docs/FlowEdge.md)
- [FlowGraph](docs/FlowGraph.md)
- [FlowNode](docs/FlowNode.md)
- [FlowWorkflowCreate](docs/FlowWorkflowCreate.md)
- [FlowWorkflowUpdate](docs/FlowWorkflowUpdate.md)
- [FooterComponent](docs/FooterComponent.md)
- [HTTPValidationError](docs/HTTPValidationError.md)
- [HeaderComponent](docs/HeaderComponent.md)
- [LimitedTimeOffer](docs/LimitedTimeOffer.md)
- [LocationInner](docs/LocationInner.md)
- [LoginRequest](docs/LoginRequest.md)
- [PhoneNumber](docs/PhoneNumber.md)
- [PhoneNumberButton](docs/PhoneNumberButton.md)
- [Position](docs/Position.md)
- [QuickReplyButton](docs/QuickReplyButton.md)
- [ReadBody](docs/ReadBody.md)
- [SendBody](docs/SendBody.md)
- [SignupRequest](docs/SignupRequest.md)
- [StartBody](docs/StartBody.md)
- [SupportedApp](docs/SupportedApp.md)
- [TemplateCreate](docs/TemplateCreate.md)
- [UpdateBusinessRequest](docs/UpdateBusinessRequest.md)
- [UpdateProfileRequest](docs/UpdateProfileRequest.md)
- [UrlButton](docs/UrlButton.md)
- [ValidationError](docs/ValidationError.md)
- [VoiceCallButton](docs/VoiceCallButton.md)

### Authorization


Authentication schemes defined for the API:
<a id="PersonalAccessToken"></a>
#### PersonalAccessToken


- **Type**: HTTP Bearer Token authentication

## About

This TypeScript SDK client supports the [Fetch API](https://fetch.spec.whatwg.org/)
and is automatically generated by the
[OpenAPI Generator](https://openapi-generator.tech) project:

- API version: `1.0.0`
- Package version: `0.1.0`
- Generator version: `7.28.0`
- Build package: `org.openapitools.codegen.languages.TypeScriptFetchClientCodegen`

The generated npm module supports the following:

- Environments
  * Node.js
  * Webpack
  * Browserify
- Language levels
  * ES5 - you must have a Promises/A+ library installed
  * ES6
- Module systems
  * CommonJS
  * ES6 module system


## Development

### Building

To build the TypeScript source code, you need to have Node.js and npm installed.
After cloning the repository, navigate to the project directory and run:

```bash
npm install
npm run build
```

### Publishing

Once you've built the package, you can publish it to npm:

```bash
npm publish
```

## License

[]()
