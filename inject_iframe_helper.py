import os

# Script to inject iframe adaptation logic to all module code.html files
ADAPTER_CODE = """
<!-- START OF IFRAME ADAPTER CODE -->
<script>
if (window.self !== window.top) {
  // Hide header and aside/sidebar elements
  const header = document.querySelector('header');
  if (header) header.style.display = 'none';
  const aside = document.querySelector('aside');
  if (aside) aside.style.display = 'none';
  
  // Adjust main element styles
  const main = document.querySelector('main');
  if (main) {
    main.style.marginLeft = '0px';
    main.style.padding = '16px';
    main.style.width = '100%';
    main.style.minHeight = '100vh';
  }
  
  // Make body scrollbar look normal and hide duplicate margins/scrollbars
  const body = document.body;
  if (body) {
    body.style.overflowX = 'hidden';
  }
}
</script>
<!-- END OF IFRAME ADAPTER CODE -->
"""

def inject_adapter():
    workspace_dir = os.path.dirname(os.path.abspath(__file__))
    injected_count = 0
    skipped_count = 0

    for root, dirs, files in os.walk(workspace_dir):
        # Skip node_modules, config and other dot folders
        if any(ignored in root for ignored in ["node_modules", ".git", ".gemini", ".agents", ".vscode"]):
            continue
            
        for file in files:
            if file == "code.html":
                filepath = os.path.join(root, file)
                
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Check if already injected
                if "START OF IFRAME ADAPTER CODE" in content:
                    print(f"Already injected: {filepath}")
                    skipped_count += 1
                    continue
                
                # Inject before </body>
                if "</body>" in content:
                    parts = content.split("</body>")
                    new_content = parts[0] + ADAPTER_CODE + "</body>" + "</body>".join(parts[1:])
                    
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                    
                    print(f"Successfully injected: {filepath}")
                    injected_count += 1
                else:
                    print(f"Warning: No </body> tag found in {filepath}")

    print(f"\nExecution summary: Injected: {injected_count}, Skipped: {skipped_count}")

if __name__ == "__main__":
    inject_adapter()
