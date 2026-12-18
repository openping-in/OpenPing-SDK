# FlowWorkflowCreate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | 
**graph** | [**FlowGraph**](FlowGraph.md) |  | 

## Example

```python
from openping.models.flow_workflow_create import FlowWorkflowCreate

# TODO update the JSON string below
json = "{}"
# create an instance of FlowWorkflowCreate from a JSON string
flow_workflow_create_instance = FlowWorkflowCreate.from_json(json)
# print the JSON string representation of the object
print(FlowWorkflowCreate.to_json())

# convert the object into a dict
flow_workflow_create_dict = flow_workflow_create_instance.to_dict()
# create an instance of FlowWorkflowCreate from a dict
flow_workflow_create_from_dict = FlowWorkflowCreate.from_dict(flow_workflow_create_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


