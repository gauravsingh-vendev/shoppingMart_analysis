[StagingDefinition = [Kind = "FastCopy"]]
section Section1;
[DataDestinations = {[Definition = [Kind = "Reference", QueryName = "HealthcareAdmissions_DataDestination", IsNewTarget = true], Settings = [Kind = "Automatic", TypeSettings = [Kind = "Table"]]]}]
shared HealthcareAdmissions = let
  Source = Lakehouse.Contents(null),
  Navigation = Source{[workspaceId = "4c647f72-70d0-482f-b854-ea34f1b43707"]}[Data],
  #"Navigation 1" = Navigation{[lakehouseId = "d6ddb2d0-5a79-49cf-a33c-4802770a7c19"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[Id = "HealthcareAdmissions", ItemKind = "Table"]}[Data]
in
  #"Navigation 2";
shared HealthcareAdmissions_DataDestination = let
  Pattern = Lakehouse.Contents([CreateNavigationProperties = false, EnableFolding = false, HierarchicalNavigation = true, EnableVorder = true, OutputMetadataRefresh = true]),
  Navigation_1 = Pattern{[workspaceId = "4c647f72-70d0-482f-b854-ea34f1b43707"]}[Data],
  Navigation_2 = Navigation_1{[lakehouseId = "4d3b6030-7332-4397-9005-7291d83dc30b"]}[Data],
  Navigation_3 = Navigation_2{[Id = "dbo", ItemKind = "Schema"]}[Data],
  TableNavigation = Navigation_3{[Id = "HealthcareAdmissions", ItemKind = "Table"]}?[Data]?
in
  TableNavigation;
