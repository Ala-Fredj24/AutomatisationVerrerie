import re

def fix_xaml():
    with open('Main.xaml', 'r', encoding='utf-8') as f:
        content = f.read()

    # Find the Huge Condition
    huge_cond_pattern = r'<If Condition="(\[\(\(\(\(.*?newsletter&quot;\)\)\)\)\)\)\)\)\)\)\)\)\)\)\)\)\)\)\)\)\)\)\)\)\)]\)" DisplayName="If" sap:VirtualizedContainerService\.HintSize="\d+,\d+" sap2010:WorkflowViewState\.IdRef="If_482">'
    huge_match = re.search(huge_cond_pattern, content)
    if not huge_match:
        print("Huge Cond not found!")
        return
    huge_cond_line = huge_match.group(0)
    huge_cond = huge_match.group(1)
    
    # We want to identify the exact string boundaries for:
    # 1. The <If.Then> block of If_482 (Block A)
    # 2. The <If.Else> block of If_482
    # 3. Inside If_482.Else, the <If.Then> block of If_481 (Block B)
    # 4. Inside If_482.Else, the <If.Else> block of If_481 (Block C)
    
    # Let's find If_482
    idx_if_482 = content.find(huge_cond_line)
    
    # Let's find If.Then for If_482
    idx_then_482 = content.find('<If.Then>', idx_if_482)
    idx_end_then_482 = content.find('</If.Then>', idx_then_482) + len('</If.Then>')
    
    block_a = content[idx_then_482:idx_end_then_482]
    
    # Let's find If.Else for If_482
    idx_else_482 = content.find('<If.Else>', idx_end_then_482)
    # The end of If_482's Else is just before </If> for If_482
    # Since there are multiple </If>, we have to be careful.
    
    print("Found Block A size:", len(block_a))

if __name__ == "__main__":
    fix_xaml()
