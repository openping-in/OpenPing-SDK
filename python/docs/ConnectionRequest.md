# ConnectionRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**waba_id** | **str** |  | 
**phone_number_id** | **str** |  | 
**access_token** | **str** |  | [optional] 
**app_secret** | **str** |  | [optional] 
**webhook_verify_token** | **str** |  | [optional] 

## Example

```python
from openping.models.connection_request import ConnectionRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ConnectionRequest from a JSON string
connection_request_instance = ConnectionRequest.from_json(json)
# print the JSON string representation of the object
print(ConnectionRequest.to_json())

# convert the object into a dict
connection_request_dict = connection_request_instance.to_dict()
# create an instance of ConnectionRequest from a dict
connection_request_from_dict = ConnectionRequest.from_dict(connection_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


