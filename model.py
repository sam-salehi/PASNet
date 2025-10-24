
import torch
import torch.nn


class PASNet(nn.Module):
    def __init__(in_nodes,path_way_nodes,hidden_nodes,out_nodes,pathway_mask):
        super(PASNet,self).__init__()

        self.l1 = nn.Linear(in_nodes,path_way_nodes)
        self.l2 = nn.Linear(path_way_nodes,hidden_nodes)
        self.l3 = nn.Linear(hidden_nodes,out_nodes)


        self.mask1 = torch.ones(pathway_nodes)
        self.mask2 = torch.ones(hidden_nodes)
        self.pathway_mask = pathway_mask

        self.softmax = nn.softmax(dim=1)
        self.sigmoid = nn.sigmoid()
    

    def forward(self,x):
        
        # mask pathways based on reactome. 
        self.l1.weight.data = self.l1.weight.data.mul(self.pathway_mask)

        x = self.l1(x)
        if self.training:
            x = x.mul(self.mask1)
        
        x = self.sigmoid(self.l2(x))
        
        if self.training:
            x = x.mul(self.mask2)

        x = self.softmax(self.l3(x))

        return x